"""Собирает trends.json из выгрузок базы «Радара трендов».
Запуск: python3 update.py trends.txt meta.txt scans.txt
Каждый файл: выгрузка коллекции, один JSON-объект {id, data} на строку.
Личные данные (рилсы и план) сюда не попадают."""
import json, os, sys

def load(path):
    out = []
    for line in open(path, encoding='utf8'):
        line = line.strip()
        if not line.startswith('{'):
            continue
        d = json.loads(line)
        if 'id' in d and isinstance(d.get('data'), dict):
            out.append({**d['data'], 'id': d['id']})
    return out

trends, meta, scans = (load(p) for p in sys.argv[1:4])
trends = [t for t in trends if t.get('active') is not False]
status = next((m for m in meta if m['id'] == 'status'), None)
need = ('title', 'category', 'summary', 'why', 'prompt')
bad = [t['id'] for t in trends if any(not t.get(k) for k in need)]
if bad or len(trends) < 3 or not status or not status.get('lastScan'):
    sys.exit(f'Данные неполные, trends.json не изменён: {bad or len(trends)}')
trends.sort(key=lambda t: t.get('rank', 99))
scans.sort(key=lambda s: str(s.get('at')), reverse=True)
status.pop('id')
scans = [{k: s[k] for k in ('id', 'at', 'text') if k in s} for s in scans]
with open('trends.json.tmp', 'w', encoding='utf8') as f:
    json.dump({'meta': status, 'scans': scans[:20], 'trends': trends}, f, ensure_ascii=False, indent=1)
os.replace('trends.json.tmp', 'trends.json')
print('Готово, трендов:', len(trends))
