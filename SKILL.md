---
name: fridge-to-table-weekly-plan
description: Turn current fridge and pantry inventory into a practical weekly family meal plan with low waste, realistic cooking time, and a simple shopping list. Use when the user wants to plan what to cook this week, consume ingredients before they spoil, reduce grocery waste, or generate family-friendly meal ideas from what they already have.
---

# Fridge To Table Weekly Plan

## Overview

Use this skill to convert real household constraints into a workable weekly menu: what is already in the fridge, what needs to be used first, who is eating, how much time is available, and what minimal shopping is needed. Prioritize execution over perfection.

## Workflow

### 1. Understand household constraints
Ask only the most important questions first:
- how many people are eating
- what ingredients are already available
- whether the user wants dinner-only or broader meal planning
- any dietary restrictions, allergies, or strong dislikes

### 2. Set household defaults
Use `scripts/household_manager.py` to store household profile basics.

### 3. Record inventory
Use `scripts/inventory_manager.py` to add or list ingredients.
Focus on:
- name
- quantity text
- category
- urgency or must-use-first flag

### 4. Generate the weekly plan
Use `scripts/weekly_planner.py` to create a practical weekly menu.
Principles:
- consume urgent items first
- keep workdays simple
- allow batch cooking and leftovers
- avoid overcomplicated meals when input is incomplete

### 5. Generate a shopping list
Use `scripts/shopping_list.py` after a weekly menu exists.
Keep the list short and utility-first.

## Output Rules

- Start with the planning focus and the most urgent ingredient.
- Show the week in a compact, day-by-day format.
- Include ingredient consumption order and minimal shopping guidance.
- If confidence is low, call it a base version and ask for the missing household data.
- Do not give medical diet advice.
- Do not recommend using suspicious or spoiled ingredients.

## Resources

### scripts/
- `household_manager.py`: manage household constraints
- `inventory_manager.py`: record and list ingredients
- `weekly_planner.py`: create a weekly menu from inventory priorities
- `shopping_list.py`: generate a minimal shopping list
- `common.py`: shared local storage helpers

### references/
- `data-schema.md`: local JSON schema
- `output-template.md`: meal-planning response structure
- `intents-and-prompts.md`: intent and follow-up rules

## Storage Rules

Default storage root: `~/.fridge-to-table/`

Files:
- `household.json`
- `inventory.json`
- `weekly_menus.json`
- `shopping_lists.json`
- `feedback.json`

## Safety Boundary

This skill gives practical household planning help. It is not a substitute for medical nutrition advice, allergy management, infant feeding guidance, or food safety certification. When ingredient safety is uncertain, advise caution and discard questionable items.
