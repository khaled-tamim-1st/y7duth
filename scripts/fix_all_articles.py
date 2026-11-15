import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

DATA_PATH = 'src/data/articles-data.json'

with open(DATA_PATH, 'r', encoding='utf-8') as f:
    articles = json.load(f)

print(f"Loaded {len(articles)} articles from {DATA_PATH}.")

fixed_counts = {
    'album_seo_stripped': 0,
    'prompt_headings_renamed': 0,
    'outline_numbers_cleaned': 0,
    'excerpts_cleaned': 0,
    'fareej_headings_added': 0,
    'khazal_history_fixed': 0
}

# 1. Known standalone heading patterns for "في الفريج" and "أهل الديرة"
def format_fareej_and_aldeira_headings(content):
    lines = content.split('\n')
    new_lines = []
    heading_count = 0
    
    for i, line in enumerate(lines):
        s = line.strip()
        if not s:
            new_lines.append(line)
            continue
            
        # If it already has markdown heading, keep it
        if s.startswith('#'):
            new_lines.append(line)
            continue
            
        # Specific known sections
        if s in ['الربط التراثي', 'الربط مع التراث الكويتي']:
            new_lines.append('## موضوعات ذات صلة في تراث الكويت')
            heading_count += 1
            continue
        if s in ['خاتمة:', 'خاتمة']:
            new_lines.append('## خاتمة')
            heading_count += 1
            continue
            
        # Criteria for standalone heading in these 40 articles:
        # - Single line under 70 chars
        # - Does NOT end with sentence punctuation: . ، ؛ ,
        # - Does NOT start with bullet or number (- 1. 2. 3. * —)
        # - Not a lead-in sentence to a bullet list (doesn't start with verbs like جاورت، اعتمد، تميزت، جمع، منح، انطلقت، تفيد، تقع، شُيد، يمتد)
        if len(s) <= 65 and not s.endswith('.') and not s.endswith('،') and not s.endswith('؛') and not s.endswith(','):
            if not re.match(r'^(\d+[\.\)]|\-|\*|\—)\s+', s):
                lead_in_verbs = ['جاورت', 'اعتمد', 'تميزت', 'جمع', 'منح', 'انطلقت', 'تفيد', 'تقع', 'شُيد', 'يمتد', 'وكان', 'عاش', 'شهد', 'يحتل', 'تضم', 'تمثل']
                first_word = s.split()[0] if s.split() else ''
                if first_word not in lead_in_verbs:
                    clean_h = s.rstrip(':').strip()
                    # Add H2
                    new_lines.append(f"## {clean_h}")
                    heading_count += 1
                    continue
                    
        new_lines.append(line)
        
    return '\n'.join(new_lines), heading_count

# Process every article
for a in articles:
    cat = a['category']
    content = a['content']
    excerpt = a['excerpt']
    slug = a['slug']
    
    # ----------------------------------------------------
    # FIX A: Strip leaked SEO frontmatter in ألبوم الذاكرة
    # ----------------------------------------------------
    if cat == 'ألبوم الذاكرة':
        if '**Slug:**' in content or '**Meta Description:**' in content:
            # Strip up to the second '---'
            parts = content.split('---')
            if len(parts) >= 3:
                # content after second '---'
                content = '---'.join(parts[2:]).strip()
                fixed_counts['album_seo_stripped'] += 1
            elif len(parts) == 2:
                content = parts[1].strip()
                fixed_counts['album_seo_stripped'] += 1
        # Also clean English parentheses in headings
        content = re.sub(r'##\s+قراءة المشهد البصري\s*\([^)]+\)', '## قراءة المشهد البصري للوثيقة الأرشيفية', content)
        content = re.sub(r'##\s+قراءة المشهد البصري للقطة الأرشيفية\s*\([^)]+\)', '## قراءة المشهد البصري للقطة الأرشيفية', content)
        content = re.sub(r'##\s+الأسئلة الشائعة الأرشيفية\s*\([^)]+\)', '## الأسئلة الشائعة الأرشيفية', content)

    # ----------------------------------------------------
    # FIX B: Clean prompt/SEO leaked headings across ALL articles
    # ----------------------------------------------------
    if 'الربط الداخلي الخماسي الشامل' in content:
        content = content.replace('## الربط الداخلي الخماسي الشامل', '## موضوعات ذات صلة في تراث الديرة')
        fixed_counts['prompt_headings_renamed'] += 1
        
    if '6. الربط الداخلي الرباعي' in content:
        content = content.replace('### 6. الربط الداخلي الرباعي', '### موضوعات ذات صلة في سفرة الديرة')
        fixed_counts['prompt_headings_renamed'] += 1
        
    if '6. الربط الداخلي التراثي' in content:
        content = content.replace('### 6. الربط الداخلي التراثي', '### موضوعات ذات صلة في سفرة الديرة')
        fixed_counts['prompt_headings_renamed'] += 1
        
    if 'الربط الداخلي مع مقالات الشبكة' in content:
        content = content.replace('## الربط الداخلي مع مقالات الشبكة', '## موضوعات ذات صلة في سفرة الديرة')
        fixed_counts['prompt_headings_renamed'] += 1
        
    if '### الربط الداخلي' in content:
        content = content.replace('### الربط الداخلي', '### موضوعات ذات صلة في سفرة الديرة')
        fixed_counts['prompt_headings_renamed'] += 1
        
    if '## الروابط الداخلية' in content:
        content = content.replace('## الروابط الداخلية', '## موضوعات متصلة من سوالف وتراث')
        fixed_counts['prompt_headings_renamed'] += 1

    # ----------------------------------------------------
    # FIX C: Clean numbered outline prefixes in سفرة الديرة
    # ----------------------------------------------------
    if cat == 'سفرة الديرة':
        content_before = content
        content = re.sub(r'###\s+2\.\s+الافتتاحية المشهدية:', '### الافتتاحية المشهدية:', content)
        content = re.sub(r'###\s+3\.\s+تاريخ ونشأة الطبق:', '### تاريخ ونشأة الطبق:', content)
        content = re.sub(r'###\s+4\.\s+الأسرار التراثية لإعداده[^\n]*:', '### الأسرار التراثية لإعداده:', content)
        content = re.sub(r'###\s+5\.\s+صندوق «مصطلحات من مطبخ الديرة»', '### صندوق «مصطلحات من مطبخ الديرة»', content)
        content = re.sub(r'###\s+7\.\s+الأسئلة الشائعة[^\n]*', '### الأسئلة الشائعة', content)
        content = re.sub(r'###\s+8\.\s+المراجع التراثية', '### المراجع التراثية', content)
        if content != content_before:
            fixed_counts['outline_numbers_cleaned'] += 1

    # ----------------------------------------------------
    # FIX D: Add H2 headings in في الفريج and أهل الديرة
    # ----------------------------------------------------
    if cat in ['في الفريج', 'أهل الديرة']:
        content, h_count = format_fareej_and_aldeira_headings(content)
        if h_count > 0:
            fixed_counts['fareej_headings_added'] += 1

    # ----------------------------------------------------
    # FIX E: Historical accuracy in قصر الشيخ خزعل
    # ----------------------------------------------------
    if slug == 'qasr-sheikh-khazal-dasman-kuwait':
        wrong_text = 'شُيد القصر في أواخر العقد الأول من القرن العشرين (قرابة عام 1916)، بعد أن أهدى الشيخ مبارك الكبير قطعة أرض فسيحة وبارزة في منطقة دسمان لصديقه الشيخ خزعل ليقيم عليها مقراً لإقامته واستقبالاته أثناء زياراته المتكررة للكويت، ونظراً لعمق الصداقة بين الرجلين.'
        correct_text = 'أهدى الشيخ مبارك الكبير قطعة أرض فسيحة وبارزة في منطقة دسمان لصديقه وحليفه الشيخ خزعل الكعبي في أواخر أيامه، وشُيد القصر في مطلع العقد الثاني من القرن العشرين (قرابة عام 1916م في عهد الشيخ جابر المبارك الصباح)، ليقيم عليه مقراً لإقامته واستقبالاته أثناء زياراته المتكررة للكويت، ونظراً لعمق الصداقة التاريخية بين الرجلين.'
        if wrong_text in content:
            content = content.replace(wrong_text, correct_text)
            fixed_counts['khazal_history_fixed'] += 1

    # ----------------------------------------------------
    # FIX F: Clean up Excerpts
    # ----------------------------------------------------
    excerpt_clean = excerpt.strip()
    # Remove leading dashes/bullets
    if excerpt_clean.startswith('-') or excerpt_clean.startswith('*'):
        excerpt_clean = re.sub(r'^[\-\*]+\s*', '', excerpt_clean).strip()
        fixed_counts['excerpts_cleaned'] += 1
    # Shorten overly long excerpts (e.g. > 350 chars) to clean stopping punctuation
    if len(excerpt_clean) > 350:
        dot_idx = excerpt_clean[:320].rfind('.')
        if dot_idx > 150:
            excerpt_clean = excerpt_clean[:dot_idx + 1].strip()
        else:
            comma_idx = excerpt_clean[:300].rfind('،')
            if comma_idx > 150:
                excerpt_clean = excerpt_clean[:comma_idx] + '...'
            
    a['content'] = content
    a['excerpt'] = excerpt_clean

# Write back to articles-data.json
with open(DATA_PATH, 'w', encoding='utf-8') as f:
    json.dump(articles, f, ensure_ascii=False, indent=2)

print("\n=== SUMMARY OF APPLIED FIXES ===")
for k, v in fixed_counts.items():
    print(f"  - {k}: {v}")
print(f"\nSuccessfully updated {DATA_PATH} with all fixes!")
