# Data Schema

Default storage root: `~/.fridge-to-table/`

## Directory layout

```text
~/.fridge-to-table/
├── household.json
├── inventory.json
├── weekly_menus.json
├── shopping_lists.json
├── feedback.json
└── reports/
```

## household.json

```json
{
  "household_id": "home_001",
  "members_count": 3,
  "member_profiles": ["2 adults", "1 child"],
  "diet_preferences": ["清淡", "儿童友好"],
  "allergies": [],
  "cooking_time_limit": 30,
  "meal_scope": "dinner",
  "budget_level": "medium",
  "goals": ["均衡", "少浪费"]
}
```

## inventory.json

```json
{
  "items": [
    {
      "ingredient_id": "ing_001",
      "name": "西兰花",
      "category": "蔬菜",
      "quantity_text": "2 颗",
      "expiry_level": "soon",
      "must_use_first": true,
      "updated_at": "2026-03-15T11:00:00+08:00"
    }
  ]
}
```

## weekly_menus.json

```json
{
  "menus": [
    {
      "menu_id": "menu_001",
      "week_start_date": "2026-03-16",
      "theme": "清库存",
      "notes": "优先用掉西兰花和鸡腿",
      "status": "active",
      "meals": [
        {
          "meal_id": "meal_001",
          "date": "2026-03-16",
          "meal_type": "dinner",
          "dish_names": ["鸡腿焖土豆", "清炒西兰花"],
          "prep_time_minutes": 30,
          "difficulty_level": "easy",
          "nutrition_tags": ["蛋白质", "蔬菜"],
          "inventory_usage": ["鸡腿", "西兰花"],
          "missing_ingredients": ["土豆"]
        }
      ]
    }
  ]
}
```

## shopping_lists.json

```json
{
  "lists": [
    {
      "list_id": "shop_001",
      "menu_id": "menu_001",
      "items": [
        {
          "item_id": "item_001",
          "name": "土豆",
          "quantity_text": "3 个",
          "reason": "周一晚餐缺口",
          "priority": "high"
        }
      ]
    }
  ]
}
```

## feedback.json

```json
{
  "feedback": [
    {
      "feedback_id": "fb_001",
      "meal_id": "meal_001",
      "liked_level": 4,
      "actual_time_minutes": 28,
      "family_acceptance": "good",
      "leftover_notes": "剩少量土豆"
    }
  ]
}
