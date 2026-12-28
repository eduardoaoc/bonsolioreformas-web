"""Run on a machine with Playwright Chromium installed: python tests/browser_smoke.py --url http://127.0.0.1:8000/ --out test-results/after
Captures screenshots at all eight requested widths and tests without motion and JS.
"""
import argparse
import json
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
from playwright.sync_api import sync_playwright

WIDTHS=[320,375,390,414,768,1024,1440,1920]

def check_cookie_notice(page):
    notice=page.locator('#cookie-notice')
    manage=page.locator('footer .cookie-manage')
    assert notice.is_visible()
    if notice.locator('.cookie-expand').is_visible():
        notice.locator('.cookie-expand').click()
    notice.locator('[data-cookie-dismiss]').click()
    assert notice.is_hidden()
    assert not any(c['name']=='bonsolio_aviso' for c in page.context.cookies())
    page.reload()
    assert notice.is_hidden()
    page.evaluate("sessionStorage.setItem('bonsolio_aviso_mostrado', Date.now() - 48 * 3600000)")
    page.reload()
    assert notice.is_visible()
    page.keyboard.press('Escape')
    assert notice.is_hidden()
    manage.click()
    assert notice.is_visible()
    notice.locator('.cookie-close').click()
    assert notice.is_hidden()
    page.evaluate('window.scrollTo(0,0)')

def check_quote(page, optional):
    # Intercept the redirect locally. Never contact WhatsApp during tests.
    page.route('https://wa.me/**', lambda route: route.fulfill(status=200,body='OK',content_type='text/html'))
    events=[]
    page.expose_function('recordConversionForTest',lambda name: events.append(name))
    page.evaluate('window.BonsolioAnalytics = { emit: name => window.recordConversionForTest(name) }')
    form=page.locator('.quote-form')
    submit=form.locator('button[type="submit"]')
    submit.click()
    assert page.locator('[name=nombre]').evaluate('(e) => !e.validity.valid')
    values={'nombre':'María Pérez','telefono':'+34 600 000 000','municipio':'Bétera'}
    if optional:
        values.update(correo='prueba+obra@example.com',proyecto='Azulejos & bañera.\n¿Ducha de 90 cm?')
    for name,value in values.items():
        form.locator(f'[name={name}]').fill(value)
    form.locator('select').select_option(label='Baño')
    form.locator('[aria-controls=quote-notice]').click()
    page.locator('#quote-notice button').click()
    form.locator('input[type=checkbox]').check()
    submit.click()
    page.wait_for_url('https://wa.me/**')
    url=urlsplit(page.url)
    assert url.path=='/34642933588'
    message=parse_qs(url.query)['text'][0]
    assert 'Baño' in message and all(value in message for value in values.values())
    assert events.count('form_start')==1 and 'form_error' in events and 'whatsapp_click' in events,events
    if not optional:
        assert 'Correo electrónico' not in message and 'Detalles del proyecto' not in message


def run(url,out,baseline=False):
    out.mkdir(parents=True,exist_ok=True);results=[]
    with sync_playwright() as pw:
        browser=pw.chromium.launch()
        for width in WIDTHS:
            height=812 if width<768 else 900 if width<1440 else 1000
            page=browser.new_page(viewport={'width':width,'height':height},reduced_motion='reduce')
            errors=[];console=[];failed=[];page.on('pageerror',lambda error:errors.append(str(error)));page.on('console',lambda message:console.append(message.text) if message.type=='error' else None);page.on('requestfailed',lambda request:failed.append({'url':request.url,'failure':request.failure}))
            page.goto(url,wait_until='networkidle');page.evaluate('document.fonts.ready')
            page.screenshot(path=str(out/f'{width}-hero.png'),animations='disabled')
            page.screenshot(path=str(out/f'{width}-full.png'),full_page=True,animations='disabled')
            actual=page.evaluate('''() => ({vw:innerWidth, scroll:document.documentElement.scrollWidth, body:document.body.scrollWidth,
                overflow:[...document.querySelectorAll('h1,h2,h3,.btn,.chip,.pcard-head,.testimonio,.google-reviews')].filter(e=>e.getBoundingClientRect().width>0&&e.scrollWidth>e.clientWidth+3).map(e=>e.textContent.trim()),
                cards:document.querySelectorAll('[data-pcard]').length})''')
            if not baseline:
                assert ' '.join(page.locator('h1').inner_text().split())=='Reformas en Valencia. Transformamos tus espacios.'
                assert actual['scroll']<=width+1 and actual['body']<=width+1,(width,actual)
                assert not actual['overflow'],(width,actual['overflow'])
                assert actual['cards']==4
                assert page.locator('#sobre-nosotros [data-count]').inner_text()=='10+'
                assert 'más de 200 clientes atendidos y satisfechos' in page.locator('#sobre-nosotros').inner_text()
                assert not errors,errors
                reviews=page.locator('#opiniones')
                if reviews.count():
                    assert page.locator('#contacto + #opiniones').count()==1
                    cards=reviews.locator('.testimonio')
                    if cards.count()>=3:
                        first,second,third=[cards.nth(i).bounding_box() for i in range(3)]
                        if width<900:
                            assert second['y']>=first['y']+first['height']
                        else:
                            assert first['y']==second['y']==third['y']
            if not baseline and width in (320,1440):
                check_cookie_notice(page)
            if width<900:
                burger=page.locator('[data-burger]');burger.click();assert burger.get_attribute('aria-expanded')=='true';page.keyboard.press('Escape');assert burger.get_attribute('aria-expanded')=='false'
            faq=page.locator('.faq-item').first;faq.locator('summary').click();assert faq.get_attribute('open') is not None
            if not baseline and width in (390,1440):
                check_quote(page,optional=width==1440)
            results.append({'width':width,'layout':actual,'errors':errors,'console_errors':console,'failed_requests':failed});page.close()
        # JS disabled: content, metadata, anchors and native FAQ remain accessible.
        page=browser.new_page(java_script_enabled=False,viewport={'width':390,'height':812},reduced_motion='reduce');page.goto(url)
        assert page.locator('h1').is_visible();assert page.locator('#servicios').is_visible();assert page.locator('link[rel=canonical]').count()==1
        if not baseline:
            assert page.locator('#sobre-nosotros [data-count]').inner_text()=='10+'
            assert 'más de 200 clientes atendidos y satisfechos' in page.locator('#sobre-nosotros').inner_text()
            assert page.locator('[data-contact-fallback]').is_visible()
            assert page.locator('.quote-form').is_hidden()
        page.close()
        # Motion enabled: scroll stacking, title reveal and menu remain functional.
        page=browser.new_page(viewport={'width':1440,'height':900},reduced_motion='no-preference');errors=[];page.on('pageerror',lambda error:errors.append(str(error)));page.goto(url)
        page.locator('#proyectos').scroll_into_view_if_needed();page.wait_for_timeout(1200)
        page.locator('[data-pcard]').nth(2).scroll_into_view_if_needed();page.wait_for_timeout(500)
        page.screenshot(path=str(out/'1440-project-scroll.png'));assert not errors,errors
        browser.close()
    (out/'results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--url',required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--baseline',action='store_true');a=p.parse_args();run(a.url,a.out,a.baseline)
