#!/usr/bin/env python3
from __future__ import annotations
import json, os, re
from pathlib import Path
from datetime import datetime, timezone, timedelta

TZ = timezone(timedelta(hours=8))

def now_iso():
    return datetime.now(TZ).replace(microsecond=0).isoformat()

def storage_root() -> Path:
    p = Path(os.environ.get('FRIDGE_TO_TABLE_HOME', '~/.fridge-to-table')).expanduser(); p.mkdir(parents=True, exist_ok=True); return p

def ensure_files():
    root = storage_root()
    defaults = {
      'household.json': {'household_id':'home_001','members_count':0,'member_profiles':[],'diet_preferences':[],'allergies':[],'cooking_time_limit':30,'meal_scope':'dinner','budget_level':'medium','goals':[]},
      'inventory.json': {'items': []},
      'weekly_menus.json': {'menus': []},
      'shopping_lists.json': {'lists': []},
      'feedback.json': {'feedback': []},
    }
    for name, data in defaults.items():
      path = root/name
      if not path.exists(): path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')

def read_json(name): ensure_files(); return json.loads((storage_root()/name).read_text(encoding='utf-8'))
def write_json(name, data): ensure_files(); (storage_root()/name).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
def slugify(text): text=re.sub(r'\s+','-',text.strip().lower()); text=re.sub(r'[^a-z0-9\-\u4e00-\u9fff]+','-',text); return re.sub(r'-+','-',text).strip('-') or 'item'
