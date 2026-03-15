#!/usr/bin/env python3
from __future__ import annotations
import argparse, json
from common import read_json, write_json

if __name__ == '__main__':
    p=argparse.ArgumentParser(); p.add_argument('--week-start', required=True); p.add_argument('--theme', default='清库存'); args=p.parse_args()
    inv=read_json('inventory.json')['items']; menus=read_json('weekly_menus.json'); priority=[i['name'] for i in inv if i.get('must_use_first') or i.get('expiry_level') in ('soon','urgent')]
    meals=[]
    days=['周一','周二','周三','周四','周五','周六','周日']
    for idx, day in enumerate(days):
        pick=priority[idx:idx+2] if priority else []
        meals.append({'meal_id':f'meal_{idx+1}','date':day,'meal_type':'dinner','dish_names':[f"{pick[0] if pick else '家常菜'}搭配"], 'prep_time_minutes':30,'difficulty_level':'easy','nutrition_tags':['家常'],'inventory_usage':pick,'missing_ingredients':[]})
    rec={'menu_id':f'menu_{args.week_start}','week_start_date':args.week_start,'theme':args.theme,'notes':'优先消耗临期食材','status':'active','meals':meals}
    menus['menus'].append(rec); write_json('weekly_menus.json', menus); print(json.dumps(rec, ensure_ascii=False, indent=2))
