import json, os, glob

untranslated = []
for pattern in [
    'frontend/src/locales/zh/theFeastOfHemlockVale/scenarios/*.json',
    'frontend/src/locales/zh/theDrownedCity/scenarios/*.json',
    'frontend/src/locales/zh/brethrenOfAsh/scenarios/*.json'
]:
    for zh_path in glob.glob(pattern):
        en_path = zh_path.replace('/zh/', '/en/')
        with open(en_path, 'r', encoding='utf-8') as f:
            en = json.load(f)
        with open(zh_path, 'r', encoding='utf-8') as f:
            zh = json.load(f)
        for k in en:
            if k in zh and isinstance(en[k], str) and en[k].startswith('<'):
                v = zh[k]
                if len(v) > 50:
                    alpha = sum(1 for c in v[:200] if ord(c) < 128 and c.isalpha())
                    if alpha > 20:
                        untranslated.append((os.path.relpath(zh_path, 'frontend/src/locales/zh'), k, len(v), alpha))

print(f'Total untranslated HTML entries: {len(untranslated)}')
for path, k, total, alpha in untranslated[:10]:
    print(f'  {path} -> {k}: {total} chars, {alpha} English letters in first 200')
