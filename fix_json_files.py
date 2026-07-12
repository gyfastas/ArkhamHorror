import os, json

zh_dir = 'frontend/src/locales/zh'
fixed_files = []

for root, dirs, files in os.walk(zh_dir):
    for f in files:
        if not f.endswith('.json'):
            continue
        path = os.path.join(root, f)
        with open(path, 'rb') as fp:
            data = fp.read()
        
        changed = False
        # Fix trailing literal \n
        if data[-2:] == bytes([92, 110]):
            data = data[:-2]
            changed = True
        
        if changed:
            with open(path, 'wb') as fp:
                fp.write(data)
            rel = os.path.relpath(path, zh_dir)
            fixed_files.append(rel)

print(f'Fixed {len(fixed_files)} files:')
for f in fixed_files:
    print(f'  {f}')
