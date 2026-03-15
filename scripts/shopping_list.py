#!/usr/bin/env python3
from __future__ import annotations
import argparse, json
from common import read_json, write_json

if __name__ == '__main__':
    p=argparse.ArgumentParser(); p.add_argument('--menu-id', required=True); args=p.parse_args()
    menus=read_json('weekly_menus.json')['menus']; lists=read_json('shopping_lists.json')
    menu=next((m for m in menus if m['menu_id']==args.menu_id), None)
    if not menu: raise SystemExit('menu not found')
    items=[]
    for idx, meal in enumerate(menu['meals'][:3], start=1):
        items.append({'item_id':f'item_{idx}','name':'万能蔬菜/蛋白补充','quantity_text':'按需','reason':meal['date']+' 缺口补充','priority':'medium'})
    rec={'list_id':'shop_'+args.menu_id,'menu_id':args.menu_id,'items':items}; lists['lists'].append(rec); write_json('shopping_lists.json', lists); print(json.dumps(rec, ensure_ascii=False, indent=2))
