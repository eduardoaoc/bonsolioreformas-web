#!/usr/bin/env python3
"""Export only the public static site; keep private source/config/docs out of webroot."""
from pathlib import Path
from shutil import copy2, copytree
import argparse
import tempfile
from build_seo import ROOT, SeoManager, require


def export_site(output):
    manager=SeoManager()
    generated=manager.outputs()
    for path, data in generated.items():
        require((ROOT/path).read_text(encoding='utf-8')==data, 'Run scripts/build_seo.py before export')
    output=Path(output).resolve()
    require(not output.exists(), f'Output already exists: {output}. Choose a new empty directory.')
    output.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        staging=Path(tmp)/'public';staging.mkdir()
        for directory in ('css','js','fonts','img'):
            copytree(ROOT/directory,staging/directory)
        for name in ('favicon.ico','sitemap.xml','robots.txt','llms.txt','_redirects'):
            copy2(ROOT/name,staging/name)
        for page in manager.pages:
            if page['status']=='published':
                dest=staging/page['file'];dest.parent.mkdir(parents=True,exist_ok=True)
                dest.write_text(manager.render_html(page, local_preview=False),encoding='utf-8')
        staging.rename(output)
    print(f'Public site exported to {output}')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('output',type=Path);args=parser.parse_args();export_site(args.output)
