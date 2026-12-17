"""Static checks for the production archive and brand integration."""
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile
from copy import deepcopy

from lxml import html
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from build_release import build_release, redirect_config
from build_seo import SeoManager


class ReleaseTests(unittest.TestCase):
    def test_brand(self):
        doc = html.fromstring((ROOT / 'index.html').read_text(encoding='utf-8'))
        logos = doc.xpath('//img[@class="logo-image"]')
        self.assertEqual(len(logos), 2)
        self.assertEqual(logos[0].get('alt'), '')
        self.assertEqual(logos[1].get('alt'), 'Bonsolio Reformas')
        for path, size in (('favicon-48.png', 48), ('favicon-192.png', 192), ('apple-touch-icon.png', 180)):
            with Image.open(ROOT / 'img' / 'optimized' / path) as icon:
                self.assertEqual(icon.size, (size, size))
        with Image.open(ROOT / 'favicon.ico') as icon:
            self.assertEqual(icon.format, 'ICO')
        self.assertTrue(doc.xpath('//link[@rel="icon" and @href="/favicon.ico"]'))

    def test_public_archive_excludes_private_data(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'release.zip'
            build_release(path)
            with ZipFile(path) as archive:
                self.assertIsNone(archive.testzip())
                names = set(archive.namelist())
                self.assertTrue({'public/index.html', 'public/sitemap.xml', 'public/robots.txt',
                                 'public/llms.txt', 'public/favicon.ico', 'nginx/http-bootstrap.conf',
                                 'nginx/https-production.conf', 'nginx/site-common.conf',
                                 'nginx/redirects.conf', 'DEPLOY.md'}.issubset(names))
                self.assertFalse(any(name.startswith(('public/.git', 'public/seo/', 'public/docs/',
                                                       'public/tests/', 'public/scripts/'))
                                     or name.endswith('.patch') for name in names))
                self.assertNotIn(b'reviews-preview', archive.read('public/index.html'))
                self.assertIn(b'X-Robots-Tag noindex', archive.read('nginx/http-bootstrap.conf'))
                self.assertNotIn(b'noindex', archive.read('nginx/https-production.conf'))

    def test_nginx_redirects_use_validated_registry(self):
        cfg = deepcopy(SeoManager().config)
        cfg['redirects'].append({'source': '/old/', 'destination': '/', 'status': 301})
        self.assertIn('location = /old/ { return 301 /$is_args$args; }', redirect_config(SeoManager(ROOT, cfg)))
