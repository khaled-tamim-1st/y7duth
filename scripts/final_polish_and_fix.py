import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

DATA_PATH = 'src/data/articles-data.json'

with open(DATA_PATH, 'r', encoding='utf-8') as f:
    articles = json.load(f)

print(f"Loaded {len(articles)} articles.")

for a in articles:
    content = a['content']
    slug = a['slug']
    
    # 1. Remove all English parenthetical text in headings (#{2,4})
    def clean_heading_english(match):
        h_prefix = match.group(1)
        h_body = match.group(2)
        # remove (Any English Words)
        clean_body = re.sub(r'\s*\([A-Za-z\s]+\)', '', h_body).strip()
        return f"{h_prefix} {clean_body}"
        
    content = re.sub(r'^(#{2,4})\s+([^\n]+)', clean_heading_english, content, flags=re.MULTILINE)
    
    # 2. Clean remaining outline numbers in headings
    # e.g. ### 8. المراجع...
    content = re.sub(r'^(#{2,4})\s+[8]\.\s+([^\n]+)', r'\1 \2', content, flags=re.MULTILINE)
    
    # 3. Fix Qasr Sheikh Khazal chronology
    if slug == 'qasr-sheikh-khazal-dasman-kuwait':
        target_phrase = 'شُيد القصر في أواخر العقد الأول من القرن العشرين (قرابة عام 1916)، بعد أن أهدى الشيخ مبارك الكبير قطعة أرض فسيحة وبارزة في منطقة دسمان لصديقه الشيخ خزعل ليقيم عليها مقراً لإقامته واستقبالاته أثناء زياراته المتكررة للكويت، ونظراً للمصاهرة والأخوة التاريخية التي ربطت بين الحاكمين.'
        replacement_phrase = 'أهدى الشيخ مبارك الكبير قطعة أرض فسيحة وبارزة في منطقة دسمان لصديقه الشيخ خزعل الكعبي في أواخر حياته، وشُيد القصر في مطلع العقد الثاني من القرن العشرين (قرابة عام 1916م في عهد الشيخ جابر المبارك الصباح)، ليقيم عليه مقراً لإقامته واستقبالاته أثناء زياراته المتكررة للكويت، ونظراً للمصاهرة والأخوة التاريخية التي ربطت بين الحاكمين.'
        if target_phrase in content:
            content = content.replace(target_phrase, replacement_phrase)
            print("✓ Successfully replaced Qasr Sheikh Khazal historical chronology!")
        else:
            print("Warning: target_phrase not found in Qasr Sheikh Khazal content!")
            
    a['content'] = content

with open(DATA_PATH, 'w', encoding='utf-8') as f:
    json.dump(articles, f, ensure_ascii=False, indent=2)

print("Saved clean data to articles-data.json")
