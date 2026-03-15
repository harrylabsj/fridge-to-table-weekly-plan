#!/usr/bin/env python3
from __future__ import annotations
import argparse, json
from common import read_json, write_json, now_iso, slugify

if __name__ == '__main__':
    p=argparse.ArgumentParser(); sub=p.add_subparsers(dest='cmd', required=True)
    a=sub.add_parser('add'); a.add_argument('--name', required=True); a.add_argument('--category', required=True); a.add_argument('--quantity-text', required=True); a.add_argument('--expiry-level', default='normal'); a.add_argument('--must-use-first', action='store_true')
    l=sub.add_parser('list')
    args=p.parse_args(); data=read_json('inventory.json')
    if args.cmd=='add':
        rec={'ingredient_id':'ing_'+slugify(args.name),'name':args.name,'category':args.category,'quantity_text':args.quantity_text,'expiry_level':args.expiry_level,'must_use_first':args.must_use_first,'updated_at':now_iso()}; data['items'].append(rec); write_json('inventory.json', data); print(json.dumps(rec, ensure_ascii=False, indent=2))
    else: print(json.dumps(data, ensure_ascii=False, indent=2))
