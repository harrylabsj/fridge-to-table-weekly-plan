#!/usr/bin/env python3
from __future__ import annotations
import argparse, json
from common import read_json, write_json

if __name__ == '__main__':
    p=argparse.ArgumentParser(); p.add_argument('--meal-id', required=True); p.add_argument('--liked-level', type=int, required=True); p.add_argument('--actual-time-minutes', type=int, required=True); p.add_argument('--family-acceptance', required=True); p.add_argument('--leftover-notes', default=''); args=p.parse_args()
    data=read_json('feedback.json')
    rec={'feedback_id':f'fb_{args.meal_id}','meal_id':args.meal_id,'liked_level':args.liked_level,'actual_time_minutes':args.actual_time_minutes,'family_acceptance':args.family_acceptance,'leftover_notes':args.leftover_notes}
    data['feedback'].append(rec)
    write_json('feedback.json', data)
    print(json.dumps(rec, ensure_ascii=False, indent=2))
