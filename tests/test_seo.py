import json
from copy import deepcopy
from pathlib import Path
import sys
import tempfile
import threading
import unittest
from functools import partial
from http.server import ThreadingHTTPServer
from urllib.request import build_opener, HTTPRedirectHandler
from urllib.error import HTTPError
from xml.etree import ElementTree as ET

from lxml import html
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from build_seo import SeoManager, marker, json_script
from rename_page import rename_config
from serve_preview import PreviewHandler
from build_dist import export_site

NS={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs): return None

class SeoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manager=SeoManager()
        cls.doc=html.fromstring((ROOT/'index.html').read_text(encoding='utf-8'))
        cls.home=cls.manager.pages[0]

    def test_build_output_is_current_and_idempotent(self):
        for path,contents in self.manager.outputs().items(): self.assertEqual((ROOT/path).read_text(encoding='utf-8'),contents,path)

    def test_initial_html_language_and_h1(self):
        self.assertEqual(self.doc.get('lang'),'es-ES')
        self.assertEqual(len(self.doc.xpath('//h1')),1)
        self.assertEqual(' '.join(self.doc.xpath('//h1')[0].text_content().split()),'Reformas en Valencia. Transformamos tus espacios.')
        self.assertTrue(self.doc.xpath('//main/section[@id="servicios"]//h3'))

    def test_head(self):
        self.assertEqual(self.doc.xpath('//title/text()'),[self.home['title']])
        for key in ('description','robots','twitter:card','twitter:image','twitter:title','twitter:description'):
            self.assertEqual(len(self.doc.xpath(f'//meta[@name="{key}"]')),1,key)
        self.assertEqual(self.doc.xpath('//meta[@name="description"]/@content'),[self.manager.description(self.home)])
        self.assertEqual(self.doc.xpath('//link[@rel="canonical"]/@href'),['https://bonsolioreformas.com/'])
        self.assertEqual(self.doc.xpath('//meta[@property="og:url"]/@content'),['https://bonsolioreformas.com/'])
        self.assertTrue(self.doc.xpath('//meta[@name="robots"]/@content')[0].startswith('index, follow'))
        self.assertFalse(self.doc.xpath('//meta[@name="keywords"]'))

    def test_jsonld_graph_and_no_fake_business_fields(self):
        scripts=self.doc.xpath('//script[@type="application/ld+json"]/text()')
        self.assertEqual(len(scripts),1)
        graph=json.loads(scripts[0])['@graph'];self.assertEqual({x['@type'] for x in graph},{'GeneralContractor','WebSite','WebPage'})
        ids={x['@id'] for x in graph}; self.assertEqual(len(ids),len(graph))
        for node in graph:
            for value in node.values():
                if isinstance(value,dict) and '@id' in value: self.assertIn(value['@id'],ids)
        business=next(x for x in graph if x['@type']=='GeneralContractor')
        for key in ('telephone','email','address','aggregateRating','review','foundingDate','priceRange'): self.assertNotIn(key,business)
        self.assertEqual(business['contactPoint']['url'],'https://wa.me/34642933588')
        self.assertEqual(business['contactPoint']['availableLanguage'],'es-ES')


    def test_no_fictional_claims(self):
        source=(ROOT/'index.html').read_text()
        for value in ('34900000000','info@bonsolioreformas.es','+200 clientes','Piso en Ruzafa','500 y 900','Añade aquí una opinión','AggregateRating','www.bonsolioreformas.es'):
            self.assertNotIn(value,source)
        self.assertFalse(self.doc.xpath('//section[@id="opiniones" or @id="experiencia"][not(ancestor::template)]'))

    def test_client_confirmed_track_record_and_no_duplicate_process(self):
        about=self.doc.xpath('//main/section[@id="sobre-nosotros"]')[0]
        self.assertEqual(about.xpath('.//strong[@data-count]/text()'),['10+'])
        self.assertIn('más de 200 clientes atendidos y satisfechos',about.text_content())
        self.assertEqual(about.xpath('.//ol/@aria-label'),['Los valores de Bonsolio Reformas'])
        self.assertNotIn('cuatro fases',about.text_content())
        self.assertIn('Más de 10 años',self.manager.description(self.home))
        self.assertIn('más de 200 clientes',self.manager.description(self.home))
        cfg=deepcopy(self.manager.config);cfg['business']['track_record']=None
        manager=SeoManager(ROOT,cfg)
        doc=html.fromstring(manager.render_html(cfg['pages'][0]))
        self.assertFalse(doc.xpath('//section[@id="sobre-nosotros"]//strong[@data-count]'))
        self.assertNotIn('200 clientes',doc.text_content())
        self.assertNotIn('10 años',manager.head(cfg['pages'][0]))
        cfg=deepcopy(self.manager.config);cfg['business']['track_record']['verified']=False
        with self.assertRaisesRegex(ValueError,'confirmation'): SeoManager(ROOT,cfg)

    def test_responsive_images_all_sections(self):
        images=self.doc.xpath('//main//img[not(ancestor::template)]')
        self.assertEqual(len(images),8)
        for img in images:
            pictures=img.xpath('ancestor::picture[1]')
            self.assertEqual(len(pictures),1)
            self.assertEqual(set(pictures[0].xpath('.//source/@type')),{'image/avif','image/webp'})
            self.assertTrue(all(source.get('sizes') for source in pictures[0].xpath('.//source')))
            if img.get('class') != 'hero-team': self.assertEqual(img.get('loading'),'lazy')
            with Image.open(ROOT/img.get('src')) as actual:
                self.assertEqual(actual.size,(int(img.get('width')),int(img.get('height'))))

    def test_review_preview_is_inert_and_after_contact(self):
        preview = self.doc.xpath('//section[@id="contacto"]/following-sibling::*[1][self::template and @id="reviews-preview"]')
        self.assertEqual(len(preview), 1)
        self.assertEqual(len(preview[0].xpath('.//section[@id="opiniones"]//article')), 3)
        self.assertIn('Vista previa con ejemplos', preview[0].text_content())
        self.assertFalse(preview[0].xpath('.//a'))

    def test_reviews_and_google_profile(self):
        cfg = deepcopy(self.manager.config)
        cfg['business']['google_business_url'] = 'https://maps.app.goo.gl/example'
        reviews = cfg['business']['reviews']
        for rating in (4, 5):
            reviews.append(dict(author='A B', quote='Opinión', verified=True, rating=rating,
                                source='https://example.com/review', service='<baño>', location='Valencia'))
        page = html.fromstring(SeoManager(ROOT,cfg).render_html(self.home, local_preview=False))
        section = page.xpath('//section[@id="contacto"]/following-sibling::*[1][@id="opiniones"]')[0]
        self.assertEqual(section.xpath('.//strong/text()'), ['4,5'])
        self.assertEqual(section.xpath('.//a[@class="google-reviews"]/@href'), [cfg['business']['google_business_url']])
        self.assertIn('<baño>', section.text_content())
        self.assertNotIn('Vista previa', section.text_content())
        reviews[0]['rating'] = 6
        with self.assertRaisesRegex(ValueError,'rating'): SeoManager(ROOT,cfg)
        reviews[0]['rating'] = 4
        reviews[0]['verified'] = False
        with self.assertRaisesRegex(ValueError,'confirmation'): SeoManager(ROOT,cfg)

    def test_existing_section_order(self):
        self.assertEqual(self.doc.xpath('//main/section/@id'),['hero','servicios','por-que-elegirnos','proceso','sobre-nosotros','proyectos','zonas','preguntas-frecuentes','contacto'])
        self.assertEqual(len(self.doc.xpath('//section[@id="sobre-nosotros"]//ol/li')),4)
        self.assertEqual(len(self.doc.xpath('//ol[@data-stack]/li[@data-pcard]')),4)
        self.assertEqual(len(self.doc.xpath('//details[@class="faq-item"]/summary/h3')),6)

    def test_quote_form_uses_configured_whatsapp(self):
        destination = 'https://wa.me/' + self.manager.business['whatsapp'][1:]
        form = self.doc.xpath('//section[@id="contacto"]//form')[0]
        self.assertEqual(form.get('action'), destination)
        self.assertEqual(self.doc.xpath('//a[@data-contact-fallback]/@href'), [destination])
        self.assertEqual(set(form.xpath('.//*[@required]/@name')), {'nombre','telefono','municipio','reforma'})
        self.assertTrue(form.xpath('.//input[@type="checkbox" and @required]'))
        self.assertTrue(self.doc.xpath('//script[@src="js/contact.js"]'))
        cfg = deepcopy(self.manager.config)
        cfg['business']['whatsapp'] = None
        self.assertNotIn('wa.me/', SeoManager(ROOT,cfg).render_html(self.home))

    def test_all_internal_links_and_assets(self):
        ids=self.doc.xpath('//*[@id]/@id');self.assertEqual(len(ids),len(set(ids)))
        for href in self.doc.xpath('//a/@href'):
            if href.startswith('#'): self.assertIn(href[1:],ids,href)
            elif href.startswith('/') and not href.startswith('//'): self.assertTrue((ROOT/href.lstrip('/')).exists(),href)
        for asset in self.doc.xpath('//img/@src|//script[@src]/@src|//link[@href]/@href'):
            if not asset.startswith(('http:','https:','//')): self.assertTrue((ROOT/asset.lstrip('/')).is_file(),asset)
        for ref in self.doc.xpath('//source/@srcset'):
            for variant in ref.split(','):
                self.assertTrue((ROOT/variant.strip().split()[0]).is_file(),variant)

    def test_accessible_media_and_social_image(self):
        for img in self.doc.xpath('//img'):
            self.assertIsNotNone(img.get('alt')); self.assertTrue(int(img.get('width'))>0 and int(img.get('height'))>0)
        self.assertEqual(self.doc.xpath('//img[@class="hero-team"]/@fetchpriority'),['high'])
        self.assertEqual(self.doc.xpath('//img[@class="hero-team"]/@loading'),['eager'])
        for img in self.doc.xpath('//ol[@data-stack]//img'):
            self.assertTrue(img.get('alt'));self.assertEqual(img.get('loading'),'lazy')
        with Image.open(ROOT/'img/og-home.jpg') as image: self.assertEqual(image.size,(1200,630))
        for filename,info in self.manager.config['media'].items():
            with Image.open(ROOT/'img'/filename) as original: self.assertEqual(original.size,(info['width'],info['height']))
            for width in info['widths']:
                for fmt in ('avif','webp'):
                    with Image.open(ROOT/'img/optimized'/f'{Path(filename).stem}-{width}.{fmt}') as im: self.assertEqual(im.width,width)

    def test_sitemap_and_robots(self):
        xml=ET.parse(ROOT/'sitemap.xml');self.assertEqual([x.text for x in xml.findall('.//s:loc',NS)],['https://bonsolioreformas.com/'])
        self.assertEqual(xml.find('.//s:lastmod',NS).text,self.home['content_updated_at'])
        robots=(ROOT/'robots.txt').read_text();self.assertIn('Sitemap: https://bonsolioreformas.com/sitemap.xml',robots)
        for directory in ('/css/','/js/','/img/','/fonts/'): self.assertNotIn('Disallow: '+directory,robots)
        self.assertIn('https://bonsolioreformas.com/',(ROOT/'llms.txt').read_text())

    def test_draft_noindex_noncanonical_exclusion(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);(root/'index.html').touch(); (root/'img').mkdir(); (root/'img/og-home.jpg').touch()
            config=deepcopy(self.manager.config)
            config['pages']=[deepcopy(self.home)]
            for path,status,index,canonical in [('/draft/','draft',True,None),('/noindex/','published',False,None),('/duplicate/','published',True,'https://bonsolioreformas.com/')]:
                file=root/path.strip('/')/'index.html';file.parent.mkdir();file.touch()
                p=deepcopy(self.home);p.update(path=path,file=file.relative_to(root).as_posix(),status=status,index=index,canonical=canonical);config['pages'].append(p)
            manager=SeoManager(root,config);xml=ET.fromstring(manager.sitemap());self.assertEqual([x.text for x in xml.findall('.//s:loc',NS)],['https://bonsolioreformas.com/'])
            self.assertIn('noindex, follow',manager.head(config['pages'][1]));self.assertIn('noindex, follow',manager.head(config['pages'][2]))
            self.assertNotIn('/draft/',manager.llms());self.assertNotIn('/noindex/',manager.llms())

    def test_unregistered_published_file_fails(self):
        cfg=deepcopy(self.manager.config);p=deepcopy(self.home);p.update(path='/missing/',file='missing/index.html');cfg['pages'].append(p)
        with self.assertRaisesRegex(ValueError,'file missing'): SeoManager(ROOT,cfg)

    def test_redirect_validation_and_rename(self):
        cfg=deepcopy(self.manager.config);p=deepcopy(self.home);p.update(path='/first/',file='first/index.html',type='service');cfg['pages'].append(p)
        cfg['redirects'].append({'source':'/old/','destination':'/first/','status':301})
        changed=rename_config(cfg,'/first/','/second/');self.assertEqual(changed['pages'][-1]['path'],'/second/')
        self.assertEqual(changed['redirects'],[{'source':'/old/','destination':'/second/','status':301},{'source':'/first/','destination':'/second/','status':301}])
        for bad in ({'source':'/loop/','destination':'/loop/','status':301},{'source':'/broken/','destination':'/missing/','status':301},{'source':'/temp/','destination':'/','status':302}):
            test=deepcopy(self.manager.config);test['redirects']=[bad]
            with self.assertRaises(ValueError): SeoManager(ROOT,test)

    def test_confirmed_content_can_be_rendered_safely(self):
        cfg=deepcopy(self.manager.config);cfg['business']['metrics']=[{'value':'+5','label':'años <confirmados>','verified':True}]
        cfg['business']['reviews']=[{'quote':'Revisión <segura>','author':'Cliente','source':'https://example.com/review','verified':True}]
        manager=SeoManager(ROOT,cfg);ind,rev=manager.conditional_sections();self.assertIn('&lt;confirmados&gt;',ind);self.assertIn('data-count',ind);self.assertIn('&lt;segura&gt;',rev)
        cfg['business']['metrics'][0]['verified']=False
        with self.assertRaises(ValueError): SeoManager(ROOT,cfg)

    def test_consent_configuration_and_escape(self):
        self.assertEqual(json.loads(self.doc.xpath('//script[@id="bonsolio-analytics-config"]/text()')[0]),{'ga4_id':None,'gtm_id':None})
        self.assertNotIn('</script>',json_script({'text':'</script>'}))
        cfg=deepcopy(self.manager.config);cfg['analytics'].update(ga4_id='G-TEST',gtm_id='GTM-TEST')
        with self.assertRaises(ValueError): SeoManager(ROOT,cfg)

    def test_privacy_navigation_and_owner(self):
        path='/politica-de-privacidad/'
        doc=html.fromstring((ROOT/path.strip('/')/'index.html').read_text(encoding='utf-8'))
        self.assertEqual(len(doc.xpath('//h1')),1)
        self.assertEqual(doc.xpath('//link[@rel="canonical"]/@href'),[self.manager.origin+path])
        self.assertEqual(doc.xpath('//meta[@name="robots"]/@content'),['noindex, follow'])
        self.assertNotIn(path, self.manager.sitemap())
        self.assertNotIn(path, self.manager.llms())
        for page in [self.doc,doc]:
            self.assertEqual(page.xpath('//footer//nav[@aria-label="Información legal"]//a/@href').count(path),1)
        self.assertEqual(self.doc.xpath('//*[@id="quote-notice"]//a[@target="_blank"]/@href'),[path])
        owner=doc.xpath('//dl[@class="legal-owner"]')[0].text_content()
        for key in ('legal_name','tax_id','legal_locality'):
            self.assertIn(self.manager.business[key],owner)
        self.assertNotIn(self.manager.business['tax_id'],self.doc.text_content())
        self.assertNotIn(self.manager.business['tax_id'],doc.find('head').text_content())
        for href in doc.xpath('//a/@href'):
            if href.startswith('/#'): self.assertTrue(self.doc.get_element_by_id(href[2:]) is not None)
            if href.startswith('#'): self.assertTrue(doc.get_element_by_id(href[1:]) is not None)
        for asset in doc.xpath('//img/@src|//script/@src|//link[@rel="stylesheet"]/@href'):
            self.assertTrue((ROOT/asset.lstrip('/')).is_file(),asset)

    def test_cookie_policy_and_shared_controls(self):
        path='/politica-de-cookies/'
        privacy='/politica-de-privacidad/'
        for route in ('/',privacy,path):
            page=html.fromstring((ROOT/route.strip('/')/'index.html').read_text(encoding='utf-8'))
            legal=page.xpath('//footer//nav[@aria-label="Información legal"]')[0]
            self.assertCountEqual(legal.xpath('.//a/@href'),[privacy,path])
            self.assertEqual(legal.xpath('.//a[@aria-current="page"]/@href'),[] if route=='/' else [route])
            self.assertEqual(legal.xpath('.//button/@aria-controls'),['cookie-notice'])
            self.assertEqual(page.xpath('//*[@id="cookie-notice" and @hidden]//a/@href'),[path])
            self.assertEqual(len(page.xpath('//script[contains(@src,"js/cookies.js")]')),1)
            if route!=path: continue
            self.assertEqual(page.xpath('//link[@rel="canonical"]/@href'),[self.manager.origin+path])
            self.assertEqual(page.xpath('//meta[@name="robots"]/@content'),['noindex, follow'])
            self.assertIn('48 horas',page.xpath('//article//dl')[0].text_content())
            self.assertNotIn('180 días',page.text_content())
            for href in page.xpath('//a[starts-with(@href,"#")]/@href'):
                self.assertIsNotNone(page.get_element_by_id(href[1:]))

    def test_shared_navigation(self):
        for route in ('/','/politica-de-privacidad/','/politica-de-cookies/'):
            page=html.fromstring((ROOT/route.strip('/')/'index.html').read_text(encoding='utf-8'))
            prefix='' if route=='/' else '/'
            self.assertEqual(page.xpath('//*[@data-burger]/@aria-controls'),['nav-menu'])
            self.assertEqual(page.xpath('//script[contains(@src,"js/navigation.js")]/@src'),[prefix+'js/navigation.js'])
            for block in ('//*[@data-nav]', '//*[@data-menu]'):
                links=block+'//a/@href'
                self.assertEqual(page.xpath(links),[prefix+href for href in self.doc.xpath(links)])

    def test_http_export_and_real_status(self):
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)/'dist';export_site(out)
            published=(out/'index.html').read_text(encoding='utf-8')
            self.assertNotIn('reviews-preview',published)
            self.assertNotIn('Marta López',published)
            self.assertFalse((out/'seo').exists());self.assertFalse((out/'docs').exists());self.assertFalse((out/'scripts').exists())
            class Handler(PreviewHandler):
                redirects={'/old/':'/'}
                def log_message(self,*args):pass
            server=ThreadingHTTPServer(('127.0.0.1',0),partial(Handler,directory=str(out)))
            worker=threading.Thread(target=server.serve_forever,daemon=True);worker.start()
            base='http://127.0.0.1:'+str(server.server_port);opener=build_opener(NoRedirect())
            try:
                for path in ('/','/politica-de-privacidad/','/politica-de-cookies/','/js/navigation.js','/js/cookies.js','/sitemap.xml','/robots.txt','/llms.txt','/img/og-home.jpg'):
                    with opener.open(base+path) as response:
                        self.assertEqual(response.status,200);response.read()
                with self.assertRaises(HTTPError) as err:opener.open(base+'/missing/')
                self.assertEqual(err.exception.code,404)
                with self.assertRaises(HTTPError) as err:opener.open(base+'/old/')
                self.assertEqual(err.exception.code,301);self.assertEqual(err.exception.headers['Location'],'/')
            finally:server.shutdown();server.server_close();worker.join()

if __name__=='__main__':unittest.main(verbosity=2)
