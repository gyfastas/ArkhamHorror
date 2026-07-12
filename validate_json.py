import os, json

zh_dir = 'frontend/src/locales/zh'
errors = []

for root, dirs, files in os.walk(zh_dir):
    for f in files:
        if not f.endswith('.json'):
            continue
        path = os.path.join(root, f)
        with open(path, 'rb') as fp:
            data = fp.read()
        # Check for trailing literal \n
        if data[-2:] == bytes([92, 110]):
            errors.append(f'  Trailing literal backslash-n: {os.path.relpath(path, zh_dir)}')
        # Check if valid JSON
        try:
            with open(path, 'r', encoding='utf-8') as fp:
                json.load(fp)
        except json.JSONDecodeError as e:
            errors.append(f'  Invalid JSON: {os.path.relpath(path, zh_dir)} - {e}')

if errors:
    print(f'Found {len(errors)} issues:')
    for e in errors:
        print(e)
else:
    print('All JSON files are valid and have no trailing literal backslash-n.')
