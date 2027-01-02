"""Проверяет offers.json перед публикацией. Запуск: python3 check.py"""
import json, os, re, sys
offers = json.load(open('offers.json', encoding='utf8'))
need = ('id', 'title', 'color', 'length', 'pitch', 'why', 'scenes', 'sound', 'caption')
bad = [f"{o.get('id')}: нет {k}" for o in offers for k in need if not o.get(k)]
bad += [f"{o.get('id')}: неверный id" for o in offers if not re.fullmatch(r'[a-z0-9-]+', str(o.get('id')))]
bad += [f"{o['id']}: нет файла {o[k]}" for o in offers for k in ('image', 'video') if o.get(k) and not os.path.isfile(o[k])]
ids = [o.get('id') for o in offers]
if len(set(ids)) != len(ids): bad.append('повторяются id')
if bad: sys.exit('Ошибки: ' + '; '.join(bad))
print('Готово, идей:', len(offers))
