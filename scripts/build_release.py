#!/usr/bin/env python3
"""Build a public static release with isolated Nginx configs and deploy guide."""
import argparse
import hashlib
from pathlib import Path
from shutil import copy2, copytree
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZIP_DEFLATED

from build_dist import export_site
from build_seo import ROOT, SeoManager, require


def redirect_config(manager):
    lines = ['# Generated from seo/site.json; never edit manually.']
    for rule in manager.redirects:
        # SeoManager validates source and destination against safe public URL syntax.
        # Avoid collisions with our canonical root index rule and protected endpoints.
        require(rule['source'] not in ('/index.html', '/_redirects'), 'Reserved server redirect source')
        lines.append('location = ' + rule['source'] + ' { return 301 ' + rule['destination'] + '$is_args$args; }')
    return '\n'.join(lines) + '\n'


def build_release(output):
    output = Path(output).resolve()
    require(not output.exists(), f'Archive already exists: {output}')
    require(output.suffix == '.zip', 'Output must end in .zip')
    manager = SeoManager()
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory() as temp:
        staging = Path(temp)
        export_site(staging / 'public')
        copytree(ROOT / 'deploy' / 'nginx', staging / 'nginx')
        (staging / 'nginx' / 'redirects.conf').write_text(redirect_config(manager), encoding='utf-8')
        copy2(ROOT / 'docs' / 'deploy' / 'VPS.md', staging / 'DEPLOY.md')
        with ZipFile(output, 'x', compression=ZIP_DEFLATED, compresslevel=6) as archive:
            for file in sorted(staging.rglob('*')):
                if file.is_file():
                    archive.write(file, file.relative_to(staging).as_posix())
    print(f'Release: {output} ({output.stat().st_size} bytes)')
    print(f'SHA256: {hashlib.sha256(output.read_bytes()).hexdigest()}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    build_release(parser.parse_args().output)
