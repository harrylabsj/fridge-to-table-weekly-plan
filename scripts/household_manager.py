#!/usr/bin/env python3
from __future__ import annotations
import argparse, json
from common import read_json, write_json

if __name__ == '__main__':
    p=argparse.ArgumentParser(); p.add_argument('--members-count', type=int); p.add_argument('--diet-preferences', nargs='*'); p.add_argument('--allergies', nargs='*'); p.add_argument('--cooking-time-limit', type=int); p.add_argument('--meal-scope'); p.add_argument('--budget-level'); p.add_argument('--goals', nargs='*'); args=p.parse_args()
    data=read_json('household.json')
    for k,v in {'members_count':args.members_count,'diet_preferences':args.diet_preferences,'allergies':args.allergies,'cooking_time_limit':args.cooking_time_limit,'meal_scope':args.meal_scope,'budget_level':args.budget_level,'goals':args.goals}.items():
        if v is not None: data[k]=v
    write_json('household.json', data); print(json.dumps(data, ensure_ascii=False, indent=2))
