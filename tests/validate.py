"""資料結構與核對清單檢查；不代表規則事實已驗證。"""
import json,re,pathlib,collections
root=pathlib.Path(__file__).resolve().parents[1]
rows=json.loads((root/'data/warbands.json').read_text())
check=json.loads((root/'data/roster-audit.json').read_text())
assert len(rows)==len(check['warbands'])==69
assert len({w['id'] for w in rows})==len(rows)
assert {w['name'] for w in rows}=={w['name'] for w in check['warbands']}
assert dict(collections.Counter(w['alliance'] for w in rows))==check['alliance_counts']
required=['id','name','zh','alliance','faction','count','members','lore','features','abilities','styles','strengths','weaknesses','deckAdvice','beginner','eligibility','sources','updated','pending','countVerification']
for w in rows:
 assert all(k in w for k in required),w['name']
 assert re.fullmatch('[a-z0-9-]+',w['id'])
 assert w['zh']!=w['name'],w['name']
 assert isinstance(w['pending'],list) and w['pending'],w['name']
 assert w['sources'] and all(s['url'].startswith('https://') for s in w['sources'])
 assert w['count'] is None or isinstance(w['count'],int) and 0<w['count']<20
 for a in w['abilities']:assert all(k in a for k in ['name','trigger','effect'])
print('PASS: 69 unique records; official roster parity; alliance counts; required fields; source URL format; ability schema')
