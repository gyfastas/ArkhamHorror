import json, os, glob, re

# Check all zh JSON files for values that are still mostly English
untranslated = []
for zh_path in glob.glob('frontend/src/locales/zh/**/*.json', recursive=True):
    en_path = zh_path.replace('/zh/', '/en/')
    if not os.path.exists(en_path):
        continue
    with open(en_path, 'r', encoding='utf-8') as f:
        en = json.load(f)
    with open(zh_path, 'r', encoding='utf-8') as f:
        zh = json.load(f)
    
    for k in en:
        if k not in zh or not isinstance(en[k], str):
            continue
        v = zh[k]
        if len(v) < 30:
            continue
        # Count English letters in first 300 chars
        alpha = sum(1 for c in v[:300] if ord(c) < 128 and c.isalpha())
        if alpha > 50:  # More than 50 English letters means mostly English
            rel = os.path.relpath(zh_path, 'frontend/src/locales/zh')
            untranslated.append((rel, k, len(v), alpha))

# Sort by alpha count descending
untranslated.sort(key=lambda x: x[3], reverse=True)
print(f'Total mostly-English entries: {len(untranslated)}')
for rel, k, total, alpha in untranslated[:30]:
    print(f'  {rel} -> {k}: {total} chars, {alpha} English letters in first 300')
