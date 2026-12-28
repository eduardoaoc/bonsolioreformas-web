#!/usr/bin/env python3
"""Build-time SEO for the existing static site; HTML is indexable without JS.

Source of truth: seo/site.json. Never infer publication status from filenames.
Run from anywhere: python scripts/build_seo.py [--check].
"""
from __future__ import annotations
import argparse
from datetime import date
import html
import json
from pathlib import Path
import re
from string import Template
import sys
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
CONFIG = 'seo/site.json'
PATH_RE = re.compile(r'^/(?:[a-z0-9]+(?:-[a-z0-9]+)*/)*$')
REDIRECT_SOURCE_RE = re.compile(r'^/(?:[a-z0-9]+(?:-[a-z0-9]+)*/)*[a-z0-9][a-z0-9._-]*(?:/)?$')
RESERVED = ('/admin/', '/dashboard/', '/api/', '/preview/', '/seo/', '/docs/', '/tests/', '/scripts/')
e = lambda value: html.escape(str(value), quote=True)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def marker(text, name, value):
    pattern = re.compile(r'([ \t]*)<!-- SEO:' + re.escape(name) + r' START -->.*?<!-- SEO:' + re.escape(name) + r' END -->', re.S)
    def sub(match):
        indent = match.group(1)
        content = '\n'.join(indent + line if line else '' for line in value.splitlines())
        return f'{indent}<!-- SEO:{name} START -->\n{content + chr(10) if content else ""}{indent}<!-- SEO:{name} END -->'
    out, n = pattern.subn(sub, text)
    require(n == 1, f'Missing or duplicate SEO marker: {name}')
    return out


def json_script(data):
    # Prevent an editor-entered </script> from closing the script element.
    return json.dumps(data, ensure_ascii=False, indent=2).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')


def secure_url(value):
    u = urlsplit(value)
    return u.scheme == 'https' and bool(u.netloc) and not u.username and not u.password


class SeoManager:
    def __init__(self, root=ROOT, config=None):
        self.root = Path(root)
        self.config = config if config is not None else json.loads((self.root / CONFIG).read_text(encoding='utf-8'))
        self.origin = self.config['origin'].rstrip('/')
        self.business = self.config['business']
        self.pages = self.config['pages']
        self.redirects = self.config.get('redirects', [])
        self.analytics = self.config.get('analytics', {})
        self.validate()

    def canonical(self, page):
        return page.get('canonical') or self.origin + page['path']

    def local_file(self, path):
        p = (self.root / path).resolve()
        require(p.is_relative_to(self.root.resolve()), f'Unsafe path: {path}')
        return p

    def expected_file(self, path):
        return path.strip('/') + '/index.html' if path != '/' else 'index.html'

    def validate(self):
        require(secure_url(self.origin) and urlsplit(self.origin).path == '' and not urlsplit(self.origin).query and not urlsplit(self.origin).fragment, 'Origin must be a bare HTTPS origin')
        paths = set()
        for p in self.pages:
            path = p['path']
            require(PATH_RE.fullmatch(path) and not path.startswith(RESERVED), f'Invalid or private page path: {path}')
            require(path not in paths, f'Duplicate page: {path}')
            paths.add(path)
            require(p['status'] in {'draft', 'published', 'archived'}, f'Invalid page status: {path}')
            require(p['file'] == self.expected_file(path), f'File does not correspond to public URL: {path}')
            if p['status'] == 'published':
                require(self.local_file(p['file']).is_file(), f'Published page file missing: {path}')
                require(p.get('title') and p.get('description'), f'Published metadata missing: {path}')
            if p.get('content_updated_at'):
                date.fromisoformat(p['content_updated_at'])
            require(secure_url(self.canonical(p)), f'Invalid canonical: {path}')
            require(type(p.get('index')) is bool and type(p.get('follow')) is bool, f'Explicit index/follow required: {path}')
            if p.get('og_image'):
                require(self.local_file(p['og_image']).is_file(), 'Social image file missing')
        require('/' in paths, 'Home required')
        seen = set()
        for r in self.redirects:
            source, dest = r['source'], r['destination']
            require(REDIRECT_SOURCE_RE.fullmatch(source) and not source.startswith(RESERVED), f'Invalid redirect source: {source}')
            require(source not in seen and source != dest, f'Duplicate / loop redirect: {source}')
            require(not any(p['path'] == source and p['status'] == 'published' for p in self.pages), f'Redirect collides with live page: {source}')
            require(any(p['path'] == dest and p['status'] == 'published' for p in self.pages), f'Redirect destination not published: {dest}')
            require(r.get('status') == 301, 'Permanent redirects must be HTTP 301')
            seen.add(source)
        require(not any(r['destination'] in seen for r in self.redirects), 'Redirect chains are not allowed')
        for key in ('telephone','whatsapp'):
            value = self.business.get(key)
            require(value is None or re.fullmatch(r'\+[1-9][0-9]{7,14}', value), f'{key}: use verified E.164 number or null')
        email = self.business.get('email')
        require(email is None or re.fullmatch(r'[^\s<>@]+@[^\s<>@]+\.[^\s<>@]+', email), 'Invalid business email')
        for item in self.business.get('social_profiles', []):
            require(secure_url(item['url']) and item.get('label'), 'Invalid social profile')
        for spec in self.business.get('metrics', []):
            require(spec.get('verified') is True and re.fullmatch(r'[+]?\d+%?', spec.get('value','')) and spec.get('label'), 'Metrics require explicit confirmation and a numeric value')
        record = self.business.get('track_record')
        if record is not None:
            require(isinstance(record, dict) and record.get('verified') is True and record.get('source') == 'client-provided',
                    'Track record requires explicit client confirmation')
            for key in ('experience_years_lower_bound', 'satisfied_clients_lower_bound'):
                require(type(record.get(key)) is int and record[key] > 0, f'Invalid track record: {key}')
        profile = self.business.get('google_business_url')
        require(profile is None or secure_url(profile), 'Invalid Google Business URL')
        for review in self.business.get('reviews', []):
            require(review.get('verified') is True and review.get('quote') and review.get('author') and secure_url(review.get('source','')), 'Reviews require explicit confirmation, author, quote and source')
            require(review['author'].strip() and review['quote'].strip(), 'Empty review author or quote')
            if 'rating' in review:
                require(type(review['rating']) is int and 1 <= review['rating'] <= 5, 'Invalid review rating')
        ga, gtm = self.analytics.get('ga4_id'), self.analytics.get('gtm_id')
        require(not (ga and gtm), 'Choose direct GA4 or GTM, not both')
        require(not ga or re.fullmatch(r'G-[A-Z0-9]+', ga), 'Invalid GA4 ID')
        require(not gtm or re.fullmatch(r'GTM-[A-Z0-9]+', gtm), 'Invalid GTM ID')

    def indexable(self, p):
        return (p['status'] == 'published' and p['index'] and self.canonical(p) == self.origin + p['path']
                and self.local_file(p['file']).is_file()
                and not any(r['source'] == p['path'] for r in self.redirects))

    def description(self, p, field='description'):
        record = self.business.get('track_record')
        variant = p.get(field + '_with_track_record')
        if record and variant:
            return Template(variant).substitute(experience=record['experience_years_lower_bound'],
                                                 clients=record['satisfied_clients_lower_bound'])
        return p.get(field) or (p['description'] if field != 'description' else '')

    def graph(self, p):
        home = self.origin + '/'
        business = {'@type':'GeneralContractor','@id':home+'#business','name':self.business['name'],'url':home,
                    'description':self.business['description'], 'areaServed':{'@type':'City','name':self.business['locality']}}
        areas = self.business.get('service_areas', [])
        if len(areas) > 1:
            business['areaServed'] = [{'@type':'City','name':name} for name in areas]
        if self.business.get('whatsapp'):
            business['contactPoint'] = {'@type':'ContactPoint', 'contactType':'customer service',
                                        'url':'https://wa.me/'+self.business['whatsapp'][1:],
                                        'availableLanguage':self.config['language']}
        if self.business.get('telephone'): business['telephone'] = self.business['telephone']
        if self.business.get('email'): business['email'] = self.business['email']
        if self.business.get('address'): business['address'] = {'@type':'PostalAddress', **self.business['address']}
        if self.business.get('social_profiles'): business['sameAs'] = [item['url'] for item in self.business['social_profiles']]
        website = {'@type':'WebSite','@id':home+'#website','url':home,'name':self.business['name'],
                   'inLanguage':self.config['language'],'publisher':{'@id':business['@id']}}
        url = self.canonical(p)
        webpage = {'@type':'WebPage','@id':url+'#webpage','url':url,'name':p['title'],'description':self.description(p),
                   'inLanguage':self.config['language'],'isPartOf':{'@id':website['@id']},'about':{'@id':business['@id']}}
        if p['type'] == 'home': webpage['mainEntity'] = {'@id':business['@id']}
        # Additional structured entities can be attached per published page after verification.
        extra = p.get('structured_data', [])
        require(isinstance(extra, list) and all(isinstance(node, dict) and '@type' in node and '@id' in node for node in extra), 'Structured data extensions need @type and stable @id')
        graph = [business,website,webpage,*extra]
        require(len({node['@id'] for node in graph}) == len(graph), 'Duplicate JSON-LD @id')
        return {'@context':'https://schema.org','@graph':graph}

    def head(self, p):
        m = lambda name, content: f'<meta name="{e(name)}" content="{e(content)}">'
        og = lambda name, content: f'<meta property="og:{name}" content="{e(content)}">'
        url = self.canonical(p)
        directive = ('index' if p['index'] and p['status']=='published' else 'noindex') + ', ' + ('follow' if p['follow'] else 'nofollow')
        if directive.startswith('index,'): directive += ', max-image-preview:large, max-snippet:-1, max-video-preview:-1'
        title, description = p['title'], self.description(p)
        lines = [f'<title>{e(title)}</title>', m('description', description), f'<link rel="canonical" href="{e(url)}">',
                 m('robots', directive), m('theme-color', self.config['theme_color']), '<link rel="icon" href="/favicon.ico" sizes="any">', '<link rel="icon" href="/img/optimized/favicon-48.png" type="image/png" sizes="48x48">', '<link rel="icon" href="/img/optimized/favicon-192.png" type="image/png" sizes="192x192">', '<link rel="apple-touch-icon" href="/img/optimized/apple-touch-icon.png" sizes="180x180">',
                 og('type', 'article' if p['type']=='article' else 'website'), og('site_name', self.business['name']),
                 og('locale',self.config['language'].replace('-','_')), og('url',url), og('title',p.get('og_title') or title),
                 og('description',self.description(p,'og_description') if p.get('og_description') or p.get('og_description_with_track_record') else description), m('twitter:card','summary_large_image' if p.get('og_image') else 'summary'),
                 m('twitter:title',p.get('og_title') or title),m('twitter:description',p.get('twitter_description') or description)]
        if p.get('og_image'):
            image = self.origin + '/' + p['og_image']
            lines += [og('image',image),og('image:width',p['og_image_width']),og('image:height',p['og_image_height']),
                      og('image:alt',p['og_image_alt']),m('twitter:image',image),m('twitter:image:alt',p['og_image_alt'])]
        for config, name in [('google_verification','google-site-verification'),('bing_verification','msvalidate.01')]:
            if self.analytics.get(config): lines.append(m(name,self.analytics[config]))
        lines += ['<script type="application/ld+json">',json_script(self.graph(p)),'</script>',
                  '<script type="application/json" id="bonsolio-analytics-config">',json_script({k:self.analytics.get(k) for k in ('ga4_id','gtm_id')}),'</script>']
        return '\n'.join(lines)

    def picture(self, filename, info):
        stem = Path(filename).stem
        require(self.local_file('img/'+filename).is_file(), f'Media source missing: {filename}')
        lines = ['<picture>']
        for extension in ['avif','webp']:
            paths = [f'img/optimized/{stem}-{width}.{extension}' for width in info['widths']]
            for path in paths: require(self.local_file(path).is_file(), f'Image variant missing: {path}')
            srcset = ', '.join(f'{path} {width}w' for width,path in zip(info['widths'],paths))
            lines.append(f'  <source type="image/{extension}" srcset="{e(srcset)}" sizes="{e(info["sizes"])}">')
        attrs = 'class="hero-team" fetchpriority="high" loading="eager"' if info.get('hero') else 'loading="lazy" decoding="async"'
        fallback_width = info.get('fallback_width')
        if fallback_width is not None:
            require(fallback_width in info['widths'], f'Unknown fallback width: {filename}')
            fallback = f'img/optimized/{stem}-{fallback_width}.webp'
            height = round(info['height'] * fallback_width / info['width'])
        else:
            fallback, fallback_width, height = 'img/'+filename, info['width'], info['height']
        lines.append(f'  <img src="{e(fallback)}" width="{fallback_width}" height="{height}" alt="{e(info["alt"])}" {attrs}>')
        return '\n'.join(lines + ['</picture>'])

    def contact_links(self):
        b = self.business
        links=[]
        if b.get('telephone'): links.append(f'<a href="tel:{e(b["telephone"])}" data-analytics="phone_click">{e(b["telephone"])}</a>')
        if b.get('whatsapp'): links.append(f'<a href="https://wa.me/{e(b["whatsapp"][1:])}" target="_blank" rel="noopener" data-analytics="whatsapp_click">WhatsApp</a>')
        if b.get('email'): links.append(f'<a href="mailto:{e(b["email"])}" data-analytics="email_click">{e(b["email"])}</a>')
        for profile in b.get('social_profiles',[]): links.append(f'<a href="{e(profile["url"])}" target="_blank" rel="noopener">{e(profile["label"])}</a>')
        return '<nav aria-label="Contacto">\n  <p class="col-title">Contacto</p>\n  <ul>\n' + '\n'.join('    <li>'+link+'</li>' for link in links) + '\n  </ul>\n</nav>' if links else ''

    def footer(self, page):
        links = []
        for item in self.pages:
            if item['type'] == 'legal' and item['status'] == 'published':
                current = ' aria-current="page"' if item['path'] == page['path'] else ''
                links.append(f'<li><a href="{e(item["path"])}"{current}>{e(item["label"])}</a></li>')
        template = self.local_file('seo/templates/footer.html').read_text(encoding='utf-8')
        return Template(template).substitute(
            HOME='' if page['type'] == 'home' else '/',
            CONTACT=self.contact_links().replace('\n', '\n        '),
            LEGAL='\n            '.join(links)).strip()

    def privacy_owner(self):
        b = self.business
        rows = [('Titular', b['legal_name']), ('NIE', b['tax_id']), ('Domicilio', b['legal_locality'])]
        fields = [f'<div><dt>{label}</dt><dd>{e(value)}</dd></div>' for label, value in rows]
        phone = b['whatsapp']
        display = re.sub(r'^(\+34)(\d{3})(\d{3})(\d{3})$', r'\1 \2 \3 \4', phone)
        fields.append(f'<div><dt>WhatsApp</dt><dd><a href="https://wa.me/{phone[1:]}">{display}</a></dd></div>')
        return '\n'.join(fields)

    def contact_cta(self):
        prefix='<p class="t-body">Cuéntanos qué espacio quieres transformar.</p>'
        b=self.business
        if b.get('whatsapp'):
            template = self.local_file('seo/templates/contact.html').read_text(encoding='utf-8')
            return Template(template).substitute(WHATSAPP='https://wa.me/'+b['whatsapp'][1:], OWNER=e(b['legal_name'])).strip()
        if b.get('telephone'): return prefix+f'\n<a href="tel:{e(b["telephone"])}" class="btn btn--primary" data-analytics="phone_click">Llamar</a>'
        if b.get('email'): return prefix+f'\n<a href="mailto:{e(b["email"])}" class="btn btn--primary" data-analytics="email_click">Solicitar presupuesto</a>'
        return '<p class="t-body">Próximamente podrás contactar con nosotros.</p>'

    def about(self):
        record = self.business.get('track_record')
        if not record:
            return ('<!-- Experience awaiting client confirmation. -->',
                    '<p class="t-body">En Bonsolio Reformas, entendemos una buena reforma como una combinación de oficio, trato humano y equilibrio entre calidad y presupuesto.</p>')
        years = record['experience_years_lower_bound']
        clients = record['satisfied_clients_lower_bound']
        badge = (f'<div class="about-number" data-reveal="stats">\n'
                 f'  <strong data-count>{years}+</strong>\n'
                 '  <span>años de experiencia en reformas</span>\n</div>')
        copy = (f'<p class="t-body">En Bonsolio Reformas, nuestra historia se ha construido obra a obra, '
                f'con más de {clients} clientes atendidos y satisfechos. Hemos aprendido que una buena reforma '
                'nace del oficio, el trato humano y el equilibrio entre calidad y presupuesto.</p>')
        return badge, copy

    def zones(self):
        areas=self.business.get('service_areas',[])
        city=self.business['locality']
        others=[area for area in areas if area != city]
        parts=['<div data-reveal="grupo">','  <div class="zonas-group">',f'    <h3>{e(city)} capital</h3>',f'    <ul class="zonas-chips"><li>{e(city)}</li></ul>','  </div>','  <div class="zonas-group">','    <h3>Municipios cercanos</h3>']
        if others: parts += ['    <ul class="zonas-chips">'+''.join(f'<li>{e(area)}</li>' for area in others)+'</ul>']
        else: parts += ['    <p class="t-small">Consulta la disponibilidad en tu municipio.</p>']
        return '\n'.join(parts+['  </div>','</div>'])

    def review_section(self, reviews, preview=False):
        def template(name):
            return self.local_file('seo/templates/'+name).read_text(encoding='utf-8').rstrip()

        def stars(score):
            label = f'{score:.1f}'.replace('.', ',')
            return (f'<span class="testimonio-stars" role="img" aria-label="{label} de 5 estrellas" '
                    f'style="--rating:{score*20:g}%">★★★★★</span>')

        profile = self.business.get('google_business_url')
        google = ''
        if profile or preview:
            icon = template('google.svg')
            if profile:
                google = (f'<a class="google-reviews" href="{e(profile)}" target="_blank" rel="noopener noreferrer">'
                          f'{icon} Ver en Google <span aria-hidden="true">↗</span></a>')
            else:
                google = f'<span class="google-reviews">{icon} Reseñas de Google</span>'
        if not reviews:
            return f'<div class="section container">{google}</div>' if google else ''

        card = Template(template('review.html'))
        rows = []
        for review in reviews:
            author = e(review['author'])
            if not preview:
                author = f'<a href="{e(review["source"])}" rel="noopener">{author}</a>'
            rows.append(card.substitute(
                STARS=stars(review['rating']) if 'rating' in review else '',
                QUOTE=e(review['quote']), AUTHOR=author,
                SERVICE=f'<span class="testimonio-service">{e(review["service"])}</span>' if review.get('service') else '',
                LOCATION=f'<small>{e(review["location"])}</small>' if review.get('location') else ''))

        summary = ''
        if all('rating' in review for review in reviews):
            average = sum(r['rating'] for r in reviews) / len(reviews)
            label = f'{average:.1f}'.replace('.', ',')
            count = f'Media de {len(reviews)} opiniones' if len(reviews) > 1 else '1 opinión'
            summary = (f'<div class="testimonios-summary"><strong>{label}</strong>'
                       f'<div>{stars(average)}<p>{count}</p></div></div>')
        return Template(template('reviews.html')).substitute(
            PREVIEW=' · Vista previa con ejemplos' if preview else '',
            SUMMARY=summary, REVIEWS='\n'.join(rows), GOOGLE=google)

    def conditional_sections(self, local_preview=True):
        metrics=self.business.get('metrics',[])
        reviews=self.business.get('reviews',[])
        indicators='<!-- Awaiting verified metrics; original section preserved in seo/templates/indicators.html. -->'
        testimonials=self.review_section(reviews)
        if metrics:
            rows='\n'.join(f'<li class="stat"><strong data-count>{e(metric["value"])}</strong><span>{e(metric["label"])}</span></li>' for metric in metrics)
            indicators=self.local_file('seo/templates/indicators.html').read_text().replace('{{METRICS}}',rows)
        if local_preview and not testimonials:
            examples=json.loads(self.local_file('seo/templates/reviews.preview.json').read_text(encoding='utf-8'))
            testimonials='<template id="reviews-preview">\n'+self.review_section(examples, preview=True)+'\n</template>'
        return indicators.strip(),testimonials.strip()

    def render_html(self,p, local_preview=True):
        path=self.local_file(p['file']); source=path.read_text(encoding='utf-8')
        source=marker(source,'HEAD',self.head(p))
        if p['type'] in ('home', 'legal'):
            nav = self.local_file('seo/templates/navigation.html').read_text(encoding='utf-8')
            source=marker(source,'NAV',Template(nav).substitute(HOME='' if p['type']=='home' else '/').strip())
            source=marker(source,'FOOTER',self.footer(p))
        if p['type']=='legal' and '<!-- SEO:PRIVACY-OWNER START -->' in source:
            source=marker(source,'PRIVACY-OWNER',self.privacy_owner())
        if p['type']=='home':
            for filename,info in self.config.get('media',{}).items():
                source=marker(source,'IMAGE '+filename,self.picture(filename,info))
            experience, about_copy = self.about()
            source = marker(source, 'ABOUT-EXPERIENCE', experience)
            source = marker(source, 'ABOUT-COPY', about_copy)
            indicators,reviews=self.conditional_sections(local_preview)
            for name,value in [('ZONES',self.zones()),('INDICATORS',indicators),('REVIEWS',reviews),('CONTACT-CTA',self.contact_cta())]: source=marker(source,name,value)
        return source

    def sitemap(self):
        root=ET.Element('urlset',{'xmlns':'http://www.sitemaps.org/schemas/sitemap/0.9'})
        for p in sorted(self.pages,key=lambda p:p['path']):
            if not self.indexable(p): continue
            url=ET.SubElement(root,'url'); ET.SubElement(url,'loc').text=self.canonical(p)
            if p.get('content_updated_at'): ET.SubElement(url,'lastmod').text=p['content_updated_at']
        ET.indent(root,space='  ')
        return '<?xml version="1.0" encoding="UTF-8"?>\n'+ET.tostring(root,encoding='unicode')+'\n'

    def robots(self):
        return 'User-agent: *\n' + ''.join('Disallow: '+path+'\n' for path in RESERVED) + '\nSitemap: '+self.origin+'/sitemap.xml\n'

    def llms(self):
        lines=['# '+self.business['name'],'','> '+self.business['description'],'','## Información principal','']
        for p in self.pages:
            if self.indexable(p): lines.append(f'- [{p["title"].replace("[", "").replace("]", "")}]({self.canonical(p)})')
        return '\n'.join(lines+['','## Ámbito geográfico','',self.business['locality']+', Comunitat Valenciana, España.','','## Idioma','','Español de España.',''])

    def redirect_file(self):
        return '# Generated from seo/site.json. Netlify-compatible; configure equivalent rules in other hosts.\n'+''.join(f'{r["source"]} {r["destination"]} 301\n' for r in self.redirects)

    def outputs(self):
        out={'sitemap.xml':self.sitemap(),'robots.txt':self.robots(),'llms.txt':self.llms(),'_redirects':self.redirect_file()}
        for p in self.pages:
            if p.get('title') and p.get('description') and self.local_file(p['file']).is_file(): out[p['file']]=self.render_html(p)
        return out


def main():
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument('--check',action='store_true'); args=parser.parse_args()
    try:
        out=SeoManager().outputs(); stale=[]
        for file,value in out.items():
            path=ROOT/file
            if args.check:
                if not path.is_file() or path.read_text(encoding='utf-8')!=value: stale.append(file)
            else: path.write_text(value,encoding='utf-8')
        if stale: raise ValueError('Generated files stale: '+', '.join(stale))
        print(('Verified' if args.check else 'Generated')+': '+', '.join(out))
    except (ValueError, KeyError, OSError) as exc:
        print(f'SEO build failed: {exc}',file=sys.stderr); return 1
    return 0

if __name__=='__main__': raise SystemExit(main())
