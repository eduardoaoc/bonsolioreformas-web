#!/usr/bin/env python3
"""Safely move a published non-home static page and register a permanent redirect.
Usage: python scripts/rename_page.py /old-slug/ /new-slug/
Review internal links and commit the page move and config together.
"""
import argparse
from copy import deepcopy
from pathlib import Path
import json
from build_seo import ROOT, CONFIG, SeoManager, PATH_RE, require


def rename_config(config, old, new):
    require(old != '/' and new != '/' and old != new and PATH_RE.fullmatch(new), 'Invalid slug change')
    cfg=deepcopy(config)
    page=next((p for p in cfg['pages'] if p['path']==old and p['status']=='published'),None)
    require(page is not None, 'Source page must be published')
    require(not any(p['path']==new for p in cfg['pages']), 'Destination page already registered')
    require(not any(r['source']==new for r in cfg['redirects']), 'Destination is already a redirect')
    page['path']=new;page['file']=new.strip('/')+'/index.html';page['canonical']=None
    for redirect in cfg['redirects']:
        if redirect['destination']==old: redirect['destination']=new
    cfg['redirects'].append({'source':old,'destination':new,'status':301})
    return cfg


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('old');parser.add_argument('new');args=parser.parse_args()
    manager=SeoManager();cfg=rename_config(manager.config,args.old,args.new)
    old=manager.local_file(manager.expected_file(args.old));new=manager.local_file(manager.expected_file(args.new))
    require(not new.exists(), 'Destination file already exists')
    new.parent.mkdir(parents=True,exist_ok=True);old.rename(new)
    try:
        SeoManager(config=cfg)
        (ROOT/CONFIG).write_text(json.dumps(cfg,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    except Exception:
        new.rename(old);raise
    print('Slug moved. Run build_seo.py; deploy _redirects or equivalent server 301 rules, and verify internal links.')

if __name__=='__main__':main()
