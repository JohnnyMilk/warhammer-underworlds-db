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

# Current format must remain consistent between roster evidence and displayed records.
formats=check['sources']['formats']['url']
for w in rows:
 assert w['eligibility']['version']=='Autumn 2026 · 2026-11-20'
 assert any(s['url']==formats for s in w['sources'])
 assert '現行格式文件完整性確認' not in w['pending']
 if w.get('memberVerification'):
  assert w['count']==len(w['members'])
  assert any(s['url']==w['memberVerification']['url'] for s in w['sources'])
 if w.get('imagePage'):
  assert w['imagePage']['url'].startswith('https://www.warhammer-community.com/en-gb/articles/')
source=json.loads((root/'data/sources.json').read_text())
assert len(source['competition']['forsaken'])==4
assert len(source['competition']['restricted'])==12
print('PASS: current format sources, verified member counts, external image-page links, 4/12 Nemesis lists')

images=json.loads((root/'data/images-audit.json').read_text())
image_rows=[w for w in rows if w.get('image')]
assert len(image_rows)==images['previewCount']
assert {w['id'] for w in rows if not w.get('image')}=={w['id'] for w in images['missing']}
for w in image_rows:
 assert w['image']['url'].startswith('https://assets.warhammer-community.com/')
 assert w['image']['sourcePage']==w['imagePage']['url']
 assert w['image']['kind'] in ['warband','representative','battle-scene']
 assert w['image']['credit']
print('PASS: image source allowlist, source-page consistency and honest image coverage')

visuals=json.loads((root/'data/visuals.json').read_text())['assets']
assert set(visuals)=={w['id'] for w in rows}
for w in rows:
 v=visuals[w['id']]
 assert v['fighters'] and v['warscrolls']
 assert len(v['warscrolls'])==(2 if v['scrollKind']=='grand-alliance' else 1)
 for u in [v['icon'],*v['warscrolls'],*[u for f in v['fighters'] for u in f.values()]]:
  assert u.startswith('https://www.underworldsdb.com/') and '/1.0/' not in u
 assert not v['legacySource'] or v['legacySource']=='https://www.underworldsdb.com/1.0/warbands.php'
print('PASS: 69 visual records, second-edition-only card URLs, separate legacy links')

# Verification status is supported by field-level evidence, not image availability.
reviewed=[w for w in rows if w.get('fieldVerification',{}).get('warscroll',{}).get('status')=='summary-reviewed']
assert len(reviewed)==source['rulesSummaryReviewedCount']==8
for w in rows:
 assert len(w['pendingKeys'])==len(set(w['pendingKeys']))==len(w['pending'])
 assert 'cards' in w['pendingKeys']
 if w in reviewed:
  assert 'rules' not in w['pendingKeys'] and len(w['abilities'])>=5
  v=w['fieldVerification']['warscroll']
  assert v['url'].startswith('https://assets.warhammer-community.com/') and v['faqPages'] and v['pages']==[1]
  assert all(w[f] for f in ['faction','lore','strengths','weaknesses','deckAdvice','beginner'])
for id in ['the-sepulchral-guard','daggok-s-stab-ladz','eyes-of-the-nine']:
 assert 'count' not in next(w for w in rows if w['id']==id)['pendingKeys']
print('PASS: unique pending categories; eight evidence-backed scroll summaries; card audit remains explicit')
