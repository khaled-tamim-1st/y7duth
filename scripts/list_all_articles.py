import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open('src/data/articles-data.json', 'r', encoding='utf-8') as f:
    articles = json.load(f)

for i, a in enumerate(articles, 1):
    print(f"{i:3d}. [{a.get('category')}] {a.get('slug')} | {a.get('title')}")
