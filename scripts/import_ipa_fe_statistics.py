"""Convert supplied IPA FE or SG Excel/ZIP files to validated, compact JSON. Standard library only."""
import argparse
import hashlib
import io
import json
import posixpath
import re
import unicodedata
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

NS = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
REL = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id'
EXAM = 'FE'
PAGE = 'https://www.ipa.go.jp/shiken/reports/toukei_fe.html'

def configure(exam):
    global EXAM, PAGE
    if exam not in ('FE', 'SG'): raise ValueError('Unsupported exam')
    EXAM = exam
    PAGE = f'https://www.ipa.go.jp/shiken/reports/toukei_{exam.lower()}.html'
KINDS = {'01_suiihyo':'monthly','02_kenbetsu':'prefecture','03_kinmusakibetsu':'industry','03_kinmusaki_pref_betsu':'industry-prefecture','04_gyomubetsu':'occupation','05_keikennensubetsu':'experience','06_jyugyoinsubetsu':'company-size','07_zaigakutyugakko':'student','08_saisyugakurekibetsu':'education','09_nenreibetsu':'age'}
FIELDS = ('applicants','examinees','passed')
SCOPE = {'prefecture':'all','industry':'all','industry-prefecture':'all','occupation':'working_adults','experience':'working_adults','company-size':'working_adults','student':'students','education':'working_adults','age':'all'}

def norm(s):
    return unicodedata.normalize('NFKC', s or '').strip()

def text(node):
    return ''.join(x.text or '' for x in node.findall('m:t',NS)+node.findall('m:r/m:t',NS))

def workbook(raw):
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        ss = [text(n) for n in ET.fromstring(z.read('xl/sharedStrings.xml'))] if 'xl/sharedStrings.xml' in z.namelist() else []
        rels = {e.get('Id'):e.get('Target') for e in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
        for sheet in ET.fromstring(z.read('xl/workbook.xml')).findall('m:sheets/m:sheet',NS):
            target = rels[sheet.get(REL)]
            path = target.lstrip('/') if target.startswith('/') else posixpath.normpath(posixpath.join('xl',target))
            rows = {}
            for row in ET.fromstring(z.read(path)).findall('m:sheetData/m:row',NS):
                cells = {}
                for c in row.findall('m:c',NS):
                    v = c.find('m:v',NS)
                    val = v.text if v is not None else None
                    if c.get('t') == 's' and val is not None: val = ss[int(val)]
                    elif c.get('t') == 'inlineStr': val = text(c.find('m:is',NS))
                    elif c.get('t') == 'e': raise ValueError(f'Excel error at {sheet.get("name")} {c.get("r")}')
                    cells[re.sub(r'\d','',c.get('r'))] = val
                rows[int(row.get('r'))] = cells
            yield sheet.get('name'), rows

def col(n):
    s = ''
    while n:
        n,r = divmod(n-1,26); s = chr(65+r)+s
    return s

def count(s):
    if s is None or s == '': return None
    if not re.fullmatch(r'\d+',s): raise ValueError(f'Not a count: {s!r}')
    return int(s)

def months(fy, n):
    return [f'{fy+(i>=9)}-{(i+3)%12+1:02d}' for i in range(n)]

def triplet(rows,r,c,decimal=False):
    vals = [rows.get(r+i,{}).get(c) for i in range(3)]
    if decimal:
        v = [float(x) if x not in (None,'') else None for x in vals]
        if any(x is not None and not 0<=x<=120 for x in v): raise ValueError('Invalid average age')
        return v
    v = [count(x) for x in vals]
    if v == [None]*3: return None
    if None in v or not v[0]>=v[1]>=v[2]>=0: raise ValueError(f'Invalid count triplet {r} {c}: {v}')
    return v

def total(vs):
    return [sum(v[i] for v in vs) for i in range(3)]

def block(rows,r,start,n,decimal=False):
    values = [triplet(rows,r,col(start+2*i),decimal) for i in range(12)]
    if any(v is None or (decimal and None in v) for v in values[:n]): raise ValueError(f'Missing published month row {r}')
    if any(v is not None and (not decimal or any(x is not None for x in v)) for v in values[n:]): raise ValueError(f'Unexpected future month row {r}')
    t = triplet(rows,r,col(start+24),decimal)
    if not decimal and total(values[:n]) != t: raise ValueError(f'Annual total mismatch row {r}')
    return values[:n], t

def verify_rate_cells(rows,r,start,n,values,t):
    for i,v in list(enumerate(values))+[(12,t)]:
        for j,(num,den) in enumerate(((v[1],v[0]),(v[2],v[1])),1):
            rate = rows.get(r+j,{}).get(col(start+2*i+1))
            if rate in (None,''): raise ValueError(f'Missing published rate row {r}, column {i}')
            if abs(float(rate)-(100*num/den if den else 0))>0.050001: raise ValueError(f'Rate mismatch row {r}, column {i}')

def source(name,raw):
    return {'file':name,'sha256':hashlib.sha256(raw).hexdigest(),'page_url':PAGE}

def load_inputs(directory):
    found={}
    def add(name,raw):
        name=Path(name).name
        m=re.fullmatch(rf'(\d{{6}})_{EXAM.lower()}_(.+)\.xlsx',name)
        if not m or m[2] not in KINDS: raise ValueError(f'Unexpected Excel: {name}')
        key=(m[1],KINDS[m[2]])
        if key in found and found[key]!=(name,raw): raise ValueError(f'Conflicting duplicate {name}')
        found[key]=(name,raw)
    for p in sorted(directory.iterdir()):
        if p.suffix.lower()=='.xlsx': add(p.name,p.read_bytes())
        elif p.suffix.lower()=='.zip' and re.fullmatch(rf'\d{{6}}_{EXAM.lower()}_toukei\.zip',p.name):
            with zipfile.ZipFile(p) as z:
                for name in z.namelist():
                    if name.endswith('.xlsx'): add(name,z.read(name))
    return found

def parse_monthly(period,name,raw):
    sheet,rows=next(workbook(raw)); records=[]; totals=[]
    fy_end=int(period[:4])-(int(period[4:])<4)
    for r, cells in rows.items():
        m=re.fullmatch(r'令和(\d+)年度',norm(cells.get('A')))
        if not m: continue
        fy=2018+int(m[1]); n=(int(period[4:])-4)%12+1 if fy==fy_end else 12
        if fy>fy_end: raise ValueError('Future fiscal year')
        values,t=block(rows,r,2,n); verify_rate_cells(rows,r,2,n,values,t)
        records.extend(dict(month=month,fiscal_year=fy,**dict(zip(FIELDS,v))) for month,v in zip(months(fy,n),values))
        totals.append(dict(fiscal_year=fy,**dict(zip(FIELDS,t))))
    if [r['month'] for r in records] != [m for y in range(2023,fy_end+1) for m in months(y,(int(period[4:])-4)%12+1 if y==fy_end else 12)]: raise ValueError('Missing monthly history')
    return {'schema_version':1,'exam':EXAM,'as_of':period[:4]+'-'+period[4:],'source':source(name,raw),'records':records,'source_totals':totals}

def parse_sheet(rows,kind,fy,n):
    start=3 if kind.startswith('industry') else 2
    for i, month in enumerate(months(fy,n)):
        y,m=map(int,month.split('-'))
        expected=f'令和{y-2018}年{m}月'
        if norm(rows[1].get(col(start+2*i))).replace(' ','')!=expected:
            raise ValueError(f'Unexpected header for {kind}: {month}')
    if norm(rows[1].get(col(start+24))).replace(' ','')!='年度合計':
        raise ValueError(f'Unexpected total header for {kind}')
    groups=[]; parent=None
    for r,cells in sorted(rows.items()):
        if r<4: continue
        a=norm(cells.get('A')); b=norm(cells.get('B')) if start==3 else ''
        if not (a or b): continue
        label=b or a
        if start==3 and a and b: parent=a
        compact=label.replace(' ','')
        if compact=='平均年齢': role='average_age'
        elif compact in ('合計','全国'): role='total'
        elif compact in ('社会人計','学生計','小計'): role='subtotal'
        else: role='category'
        values,t=block(rows,r,start,n,role=='average_age')
        if role!='average_age': verify_rate_cells(rows,r,start,n,values,t)
        groups.append({'label':label,'parent':parent if b else None,'role':role,'source_row':r,'monthly':values,'total':t})
    ts=[g for g in groups if g['role']=='total']
    if len(ts)!=1: raise ValueError('Expected exactly one grand total')
    cats=[g for g in groups if g['role']=='category']
    for i in range(n):
        if total([g['monthly'][i] for g in cats])!=ts[0]['monthly'][i]: raise ValueError(f'Category reconciliation failed for {kind}, month {i}')
    if total([g['total'] for g in cats])!=ts[0]['total']: raise ValueError('Category annual total mismatch')
    if kind.startswith('industry'):
        for sub in [g for g in groups if g['role']=='subtotal']:
            matching=[g for g in cats if g['parent']==sub['parent']]
            if not matching or total([g['total'] for g in matching])!=sub['total']: raise ValueError('Industry subtotal mismatch')
            for i in range(n):
                if total([g['monthly'][i] for g in matching])!=sub['monthly'][i]: raise ValueError('Industry monthly subtotal mismatch')
    if kind=='occupation':
        pending=[]
        for g in groups:
            if g['role']=='category': pending.append(g)
            elif g['role']=='subtotal':
                if not pending or total([v['total'] for v in pending])!=g['total']: raise ValueError('Occupation subtotal mismatch')
                for i in range(n):
                    if total([v['monthly'][i] for v in pending])!=g['monthly'][i]: raise ValueError('Occupation monthly subtotal mismatch')
                for v in pending: v['parent']=f'小計（行{g["source_row"]}）'
                pending=[]
        if pending: raise ValueError('Unreconciled occupation category')
    return groups

def build(inputs):
    periods=sorted({p for p,k in inputs})
    if not periods: raise ValueError('No IPA source files found')
    latest=periods[-1]; datasets={}
    for period in periods:
        if not 1<=int(period[4:])<=12: raise ValueError(f'Invalid source period: {period}')
    last_fy=int(latest[:4])-(int(latest[4:])<4)
    if periods != [f'{fy+1}03' for fy in range(2023,last_fy)]+[latest]:
        raise ValueError('Expected one complete set per fiscal year, from 2023 through latest')
    for p in periods:
        missing=set(KINDS.values())-{k for period,k in inputs if period==p}
        if missing: raise ValueError(f'Missing {p}: {sorted(missing)}')
    monthly=parse_monthly(latest,*inputs[latest,'monthly']); datasets['monthly']=monthly
    for p in periods[:-1]:
        old=parse_monthly(p,*inputs[p,'monthly']); prefix=[r for r in monthly['records'] if r['month']<=old['as_of']]
        if old['records']!=prefix: raise ValueError(f'Historical trend discrepancy {p}')
    for p in periods:
        fy=int(p[:4])-(int(p[4:])<4); n=(int(p[4:])-4)%12+1
        if p!=latest and n!=12: raise ValueError(f'Historical file not year-end: {p}')
        for kind in SCOPE:
            name,raw=inputs[p,kind]
            entry={'fiscal_year':fy,'as_of':p[:4]+'-'+p[4:],'months':months(fy,n),'source':source(name,raw),'sheets':[]}
            for name_,rows in workbook(raw):
                entry['sheets'].append({'name':name_,'groups':parse_sheet(rows,kind,fy,n)})
            if len(entry['sheets'])!=(47 if kind=='industry-prefecture' else 1): raise ValueError(f'Unexpected sheet count: {kind}')
            datasets.setdefault(kind,{'schema_version':1,'exam':EXAM,'dataset':kind,'scope':SCOPE[kind],'fields':list(FIELDS),'years':[]})['years'].append(entry)
    for i,p in enumerate(periods):
        fy=int(p[:4])-(int(p[4:])<4)
        expected=[[r[k] for k in FIELDS] for r in monthly['records'] if r['fiscal_year']==fy]
        def get(kind): return datasets[kind]['years'][i]['sheets'][0]['groups']
        def vals(kind): return next(g['monthly'] for g in get(kind) if g['role']=='total')
        for kind in ('age','prefecture','industry'):
            if vals(kind)!=expected: raise ValueError(f'National reconciliation: {p} {kind}')
        for kind,parent in [('student','学生'),('occupation','社会人'),('experience','社会人'),('company-size','社会人'),('education','社会人')]:
            ref=next(g['monthly'] for g in get('industry') if g['role']=='subtotal' and g['parent']==parent)
            if vals(kind)!=ref: raise ValueError(f'Population reconciliation: {p} {kind}')
        # Each regional sheet matches the prefecture table; regional industries sum to national industries.
        regional=datasets['industry-prefecture']['years'][i]['sheets']
        prefectures={g['label']:g for g in get('prefecture') if g['role']=='category'}
        if set(prefectures)!={s['name'] for s in regional}: raise ValueError(f'Prefecture labels differ: {p}')
        national={(g['parent'],g['label'],g['role']):g for g in get('industry')}
        for sheet in regional:
            gs=sheet['groups']; g=next(g for g in gs if g['role']=='total')
            if g['monthly']!=prefectures[sheet['name']]['monthly']: raise ValueError(f'Regional population mismatch {p} {sheet["name"]}')
            if {(g['parent'],g['label'],g['role']) for g in gs}!=set(national): raise ValueError('Industry labels differ')
        for key,g in national.items():
            others=[next(x for x in s['groups'] if (x['parent'],x['label'],x['role'])==key) for s in regional]
            for j,v in enumerate(g['monthly']):
                if total([x['monthly'][j] for x in others])!=v: raise ValueError(f'Regional industry mismatch {p} {key}')
    return datasets

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input_dir',type=Path); parser.add_argument('output_dir',type=Path)
    parser.add_argument('--exam', choices=('FE','SG'), default='FE')
    args=parser.parse_args(); configure(args.exam); inputs=load_inputs(args.input_dir); data=build(inputs)
    args.output_dir.mkdir(parents=True,exist_ok=True)
    for kind, obj in data.items():
        (args.output_dir/(kind+'.json')).write_text(json.dumps(obj,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf-8')
    print(f'Validated {len(inputs)} workbooks; wrote {len(data)} datasets.')

if __name__=='__main__': main()
