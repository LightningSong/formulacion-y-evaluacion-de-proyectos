"""Auditoría reproducible de APF1–3. No asigna notas ni sustituye revisión visual.

Ejecutar con Python que disponga de lxml, Pillow y pypdf:
    python validar_docx.py --pdf-dir RUTA_QA
La ruta del proyecto se deduce de este archivo. No modifica los entregables.
"""
from pathlib import Path
from zipfile import ZipFile
from collections import Counter
from copy import deepcopy
from decimal import Decimal as D, ROUND_HALF_UP
from hashlib import sha256
from urllib.parse import unquote
from lxml import etree
from PIL import Image
from pypdf import PdfReader
import argparse, io, json, math, posixpath, re

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).parent
NS = {'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
      'm':'http://schemas.openxmlformats.org/officeDocument/2006/math',
      'r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
      'a':'http://schemas.openxmlformats.org/drawingml/2006/main',
      'wp':'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing'}
TESTS, DOCS, TABLES, TEXTS = [], [], {}, {}
BASE_HASH = {1:'aca01c3fca75c1d1e9c677185adaf2980f14b80b95c0750a0fc38134e60978d1',
             2:'c5eb87f2f59b81a1334a1fbee9da9368aa538fa20b6f571b2ede47e449dd9a87',
             3:'04aca0c8fe35ef25009c1eb0d9f48469fc4134c20ae7737181c969dced40d7d3'}
SOURCE_HASH = {1:'76ab2ba339c9a8b69be6b38933461ab8c95bf051a8bc67a8a4520ad951c423b9',
               2:'36803bef3dabc1a514704efce005a450197825cac065ee1d224fd1c5eab5de7c',
               3:'c1428dd2acfaedcc2c5aecc0f26bf8d76a800d8ea19cfefe6f78dd27eaf0aa9d'}

def check(scope, name, ok, detail='', severity='FAIL'):
    TESTS.append({'ambito':scope,'prueba':name,'estado':'PASS' if ok else severity,'detalle':detail})

def money(x): return D(str(x)).quantize(D('.01'), rounding=ROUND_HALF_UP)
def num(s):
    m=re.search(r'[−+\-]?\d+(?:,\d{3})*(?:\.\d+)?',s)
    return D(m.group().replace(',','').replace('−','-')) if m else D(0)
def nums(s):
    if isinstance(s,list):s=' '.join(s)
    s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'\1',s)
    return Counter(re.findall(r'(?<!\w)[−+\-]?\d+(?:,\d{3})*(?:\.\d+)?',s))
def norm(s):
    s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'\1',s)
    s=re.sub(r'\$.*?\$','',s)
    return re.sub(r'\s+',' ',re.sub(r'[`*\\]','',s)).strip().casefold()
def table_data(root, plain=False):
    if plain:
        root=deepcopy(root)
        for e in root.findall('.//m:oMath',NS):e.getparent().remove(e)
    return [[[''.join(c.xpath('.//w:t/text()|.//m:t/text()',namespaces=NS))
              for c in row.findall('w:tc',NS)] for row in t.findall('w:tr',NS)]
            for t in root.findall('w:body/w:tbl',NS)]
def md_tables(lines):
    tables=[];i=0
    while i<len(lines):
        if lines[i].startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].startswith('|'):
                cells=[c.strip() for c in lines[i].strip()[1:-1].split('|')]
                if not all(re.match(r'^:?-+:?$',c) for c in cells):rows.append(cells)
                i+=1
            tables.append(rows)
        else:i+=1
    return tables
def join_stress(t):
    combined=[a+b[1:] for a,b in zip(t[3],t[4])]
    return t[:3]+[combined]+t[5:]
def near(scope,label,actual,expected,tol=D('.01')):
    check(scope,label,abs(D(str(actual))-D(str(expected)))<=tol,
          f'calculado={actual}; documento/referencia={expected}; tolerancia={tol}')
def npv(cf,r): return sum(float(x)/(1+r)**i for i,x in enumerate(cf))
def irr(cf):
    lo,hi=0.,3.
    for _ in range(150):
        mid=(lo+hi)/2
        if npv(cf,mid)>0:lo=mid
        else:hi=mid
    return (lo+hi)/2
def pri(cf,r=0):
    pending=-float(cf[0])
    for year,value in enumerate(cf[1:],1):
        val=float(value)/(1+r)**year
        if val>=pending:return year-1+pending/val
        pending-=val
    return None

def audit_package(n,pdf_dir):
    scope=f'APF{n}'
    path=ROOT/f'entregables/APF Word/APF{n}_Avance_Proyecto_Final_{n}.docx'
    source_path=ROOT/f'entregables/APF{n}_Avance_Proyecto_Final_{n}.md'
    source=source_path.read_text(encoding='utf8')
    body=source.split({1:'## 1. Introducción',2:'## Resumen Ejecutivo Técnico',3:'## Introducción'}[n],1)[1]
    editorial = None
    if n == 3:
        editorial = json.loads((OUT/'apf3_edicion_editorial.json').read_text(encoding='utf8'))
        # Los anexos B y C se conservan en el Markdown interno por decisión editorial.
        body = body.split('### Anexo B:', 1)[0]
    lines=body.splitlines();expected=md_tables(lines)
    digest=sha256(path.read_bytes()).hexdigest()
    check(scope,'Word correspondiente a la revisión vigente',digest==BASE_HASH[n],digest)
    check(scope,'Markdown académico conservado',sha256(source_path.read_bytes()).hexdigest()==SOURCE_HASH[n])
    with ZipFile(path) as z:
        check(scope,'Paquete ZIP íntegro',z.testzip() is None)
        for name in z.namelist():
            if name.endswith(('.xml','.rels')):etree.fromstring(z.read(name))
        check(scope,'Todos los XML del paquete son válidos',True)
        root=etree.fromstring(z.read('word/document.xml'))
        alltext=' '.join(root.xpath('//*[local-name()="t"]/text()'));TEXTS[n]=alltext
        actual=table_data(root);plain=table_data(root,True);TABLES[n]=actual
        check(scope,'Cantidad de tablas de Word',len(actual)=={1:23,2:29,3:12}[n],str(len(actual)))
        if n==3:actual=join_stress(actual);plain=join_stress(plain)
        malformed=[{'tabla':ti,'fila':ri,'celdas':len(row),'esperadas':len(t[0])}
                   for ti,t in enumerate(expected,1) for ri,row in enumerate(t,1) if len(row)!=len(t[0])]
        check(scope,'Filas Markdown rectangulares',not malformed,json.dumps(malformed),severity='WARN')
        # La tabla de §1.2 en APF3 ya cuenta con cinco celdas en ambos formatos.
        mismatch=[];cells=0
        for ti,(e,a,p) in enumerate(zip(expected,actual,plain),1):
            if len(e)!=len(a):mismatch.append([ti,'cantidad de filas'])
            for ri,(er,ar,pr) in enumerate(zip(e[1:],a[1:],p[1:]),1):
                if nums(er)!=nums(ar):mismatch.append([ti,ri,'números'])
                for ci,ec in enumerate(er):
                    if ci>=len(pr) or norm(ec)!=norm(pr[ci]):mismatch.append([ti,ri,ci,'texto'])
                    cells+=1
        check(scope,'Integridad de todas las tablas de origen',not mismatch and len(expected)==len(actual),
              f'{cells} celdas de cuerpo; diferencias={mismatch[:10]}; cabeceras abreviadas para maquetación')
        cp=deepcopy(root)
        for e in cp.findall('.//m:oMath',NS):e.getparent().remove(e)
        paras=[norm(''.join(p.xpath('.//w:t/text()',namespaces=NS))) for p in cp.findall('w:body/w:p',NS)]
        missing=[];paragraphs=0;fence=False
        for line in lines:
            s=line.strip()
            if s.startswith('```'):fence=not fence;continue
            if fence or not s or s.startswith(('|','#','$$','![')) or s=='---':continue
            s=re.sub(r'^>\s?','',s)
            if s.startswith('$$') or re.match(r'^\[!\w+\]$',s):continue
            s=re.sub(r'^([-]|\d+\.)\s+','',s);needle=norm(s)
            present = any(needle in p for p in paras)
            if not present and editorial:
                alternatives = [norm(change['revisado']) for change in editorial['reemplazos']
                                if needle in norm(change['original'])]
                present = any(revised and revised in p for revised in alternatives for p in paras)
            if not present:missing.append(needle[:120])
            paragraphs+=1
        check(scope,'Cobertura de la prosa de origen',not missing,f'{paragraphs} párrafos; faltantes={missing[:5]}')
        if editorial:
            revisions = [norm(change['revisado']) for change in editorial['reemplazos']]
            check(scope,'Redacciones autorizadas presentes',all(
                revised and any(revised in p for p in paras) for revised in revisions),
                f'{len(revisions)} correspondencias editoriales verificadas')
            summary = editorial['resumen_ejecutivo']
            check(scope,'Resumen ejecutivo completo y breve',
                  len(' '.join(summary).split()) <= 180 and
                  all(any(norm(s) in p for p in paras) for s in summary))
            check(scope,'Material de preparación reservado al Markdown',
                  'Anexo B:' not in alltext and 'Anexo C:' not in alltext and
                  '### Anexo B:' in source and '### Anexo C:' in source)
            snapshot_path = ROOT/editorial['respaldo']
            snapshot_ok = snapshot_path.exists() and sha256(
                snapshot_path.read_bytes()).hexdigest() == editorial['sha256_respaldo']
            check(scope,'Respaldo anterior a la edición íntegro',snapshot_ok)
            if snapshot_ok:
                with ZipFile(snapshot_path) as previous:
                    old_root = etree.fromstring(previous.read('word/document.xml'))
                    check(scope,'Doce tablas técnicas conservadas íntegramente',
                          table_data(old_root)[:12] == TABLES[n])
                    equations = lambda x: [''.join(m.xpath('.//m:t/text()',namespaces=NS))
                                          for m in x.findall('.//m:oMath',NS)]
                    check(scope,'Ecuaciones de la versión validada conservadas',
                          equations(old_root) == equations(root))
                    old_media = {name:sha256(previous.read(name)).hexdigest()
                                 for name in previous.namelist() if name.startswith('word/media/')}
                    new_media = {name:sha256(z.read(name)).hexdigest()
                                 for name in z.namelist() if name.startswith('word/media/')}
                    check(scope,'Figuras de la versión validada conservadas',old_media == new_media)
        check(scope,'Sin menciones internas prohibidas',not re.search(r'biblia|can[oó]nic[oa]|Equipo Taller KAISEN',alltext,re.I))
        check(scope,'Sin código, marcas de conversión o campos rotos',not re.search(r'\\(?:text|frac|underbrace)\{|```|\[!(?:NOTE|WARNING|IMPORTANT)\]|\ufffd|Error!|¡Error!',alltext))
        check(scope,'Sin comentarios ni cambios pendientes',not root.xpath('.//w:ins|.//w:del|.//w:commentRangeStart',namespaces=NS))
        rels=etree.fromstring(z.read('word/_rels/document.xml.rels'));ids={r.get('Id') for r in rels}
        bad=[];local=[]
        for rel in rels:
            target=rel.get('Target')
            if rel.get('TargetMode')=='External':
                if not re.match(r'^(https?://|mailto:)',target):
                    local.append(target)
                    if not (path.parent/unquote(target)).resolve().exists():bad.append(target)
            elif posixpath.normpath(posixpath.join('word',target)) not in z.namelist():bad.append(target)
        for el in root.iter():
            for k,v in el.attrib.items():
                if k.startswith('{'+NS['r']+'}') and v not in ids:bad.append(v)
        check(scope,'Relaciones internas y enlaces locales válidos',not bad,f'locales={local}; errores={bad}')
        bookmarks={el.get('{'+NS['w']+'}name') for el in root.findall('.//w:bookmarkStart',NS)}
        missinganchors=[el.get('{'+NS['w']+'}anchor') for el in root.findall('.//w:hyperlink',NS)
                        if el.get('{'+NS['w']+'}anchor') and el.get('{'+NS['w']+'}anchor') not in bookmarks]
        fields=root.findall('.//w:instrText',NS)
        check(scope,'Anclas de navegación válidas',not missinganchors)
        check(scope,'Campo TOC para regenerar índice completo',sum(' TOC ' in (f.text or '') for f in fields)==1,'')
        if editorial:
            index = root.xpath('//w:p[w:pPr/w:pStyle[starts-with(@w:val,"TDC")]]',namespaces=NS)
            toc_fields = [f.text or '' for f in fields if ' TOC ' in (f.text or '')]
            index_clean = bool(index) and len(toc_fields) == 1 and '\\n' in toc_fields[0]
            index_clean = index_clean and not any(p.xpath(
                './/w:r/w:tab|.//w:instrText[contains(text(),"PAGEREF")]|'
                'w:pPr/w:tabs/w:tab[@w:leader="dot"]',namespaces=NS) for p in index)
            check(scope,'Índice con títulos vigentes y sin números de página ni relleno',index_clean)
        eq=len(root.findall('.//m:oMath',NS));drawings=root.findall('.//w:drawing',NS)
        check(scope,'Cantidad de ecuaciones nativas',eq=={1:0,2:55,3:47}[n],str(eq))
        check(scope,'Cantidad de figuras y logotipo',len(drawings)=={1:1,2:7,3:3}[n],f'{len(drawings)-1} figuras + 1 logotipo')
        blobs=[];media=[];vectors=[]
        for name in z.namelist():
            if name.startswith('word/media/'):
                if name.lower().endswith('.svg'):
                    data=z.read(name)
                    vector=etree.fromstring(data)
                    assert etree.QName(vector).localname=='svg'
                    svg_refs=root.xpath('//*[local-name()="svgBlip"]/@r:embed',namespaces=NS)
                    if any(rel.get('Id') in svg_refs and posixpath.normpath(posixpath.join('word',rel.get('Target')))==name for rel in rels):
                        vectors.append(data)
                    media.append({'parte':name,'sha256':sha256(data).hexdigest()})
                    continue
                im=Image.open(io.BytesIO(z.read(name)));im.load();blobs.append(im.convert('RGBA'))
                media.append({'parte':name,'pixeles':im.size,'sha256':sha256(z.read(name)).hexdigest()})
        check(scope,'Todas las imágenes embebidas decodifican',True,f'{len(media)} imágenes')
        if n==2:
            official=[]
            for rel in re.findall(r'!\[[^\]]*\]\(([^)]+)\)',source):
                if rel.lower().endswith('.svg'):
                    official.append([rel,(source_path.parent/rel).read_bytes() in vectors])
                    continue
                im=Image.open(source_path.parent/rel).convert('RGBA')
                match=any(i.size==im.size and i.tobytes()==im.tobytes() for i in blobs)
                official.append([rel,match])
            check(scope,'Cuatro figuras oficiales verificadas (PNG por píxeles y SVG por contenido)',len(official)==4 and all(x[1] for x in official),str(official))
        widths=[]
        for e in root.findall('.//wp:extent',NS):widths.append(int(e.get('cx')))
        sect=root.find('.//w:sectPr',NS);pg=sect.find('w:pgSz',NS);mar=sect.find('w:pgMar',NS)
        val=lambda e,k:int(e.get('{'+NS['w']+'}'+k))
        usable=(val(pg,'w')-val(mar,'left')-val(mar,'right'))*635
        check(scope,'Imágenes dentro del ancho útil',all(w<=usable+635 for w in widths),f'ancho útil={usable} EMU')
        spacing=Counter()
        for p in root.findall('w:body/w:p',NS):
            sp=p.find('w:pPr/w:spacing',NS)
            if sp is not None:spacing[sp.get('{'+NS['w']+'}line','sin línea')]+=1
        if n==2:
            check(scope,'Interlineado institucional 1.5 en el cuerpo',spacing['259']==0,
                  f'259/240 = 1.0792 líneas en {spacing["259"]} párrafos; requisito: 360/240 = 1.5')
        docs={'apf':n,'archivo':str(path.relative_to(ROOT)),'sha256':digest,'bytes':path.stat().st_size,
              'tablas_word':len(TABLES[n]),'celdas_cuerpo':cells,'parrafos_cotejados':paragraphs,
              'ecuaciones':eq,'figuras':len(drawings)-1,'imagenes':media,'espaciado_directo':dict(spacing)}
        if pdf_dir:
            pdfpath=pdf_dir/f'apf{n}.pdf';reader=PdfReader(pdfpath)
            texts=[p.extract_text() or '' for p in reader.pages]
            check(scope,'PDF de revisión sin errores de campos',not re.search(r'Error!|¡Error!|Reference source not found','\n'.join(texts)))
            check(scope,'Paginación de la revisión vigente',len(texts)=={1:21,2:48,3:18}[n],str(len(texts)))
            docs['paginas']=len(texts)
            docs['paginas_figuras']=[i+1 for i,p in enumerate(reader.pages) if len(p.images)>0]
        DOCS.append(docs)

def audit_arithmetic():
    a,b,c=TABLES[1],TABLES[2],TABLES.get(3)
    totals = [
        ('Producción APF1',a[15],range(1,14),2,14),
        ('Tangibles APF1',a[16],range(1,5),2,5),
        ('CVU APF1',a[17],range(1,16),1,16),
        ('CF caja APF1',a[18],range(1,25),1,25),
        ('Producción APF2',b[18],range(1,14),2,14),
        ('Planilla base APF2',b[5],range(1,9),3,9),
        ('Complementos APF2',b[5],range(1,9),4,9),
        ('Remuneración computable APF2',b[5],range(1,9),5,9),
        ('Cargas laborales APF2',b[6],range(1,8),2,8),
        ('CF caja APF2',b[22],range(1,25),2,25),
        ('Entradas masa APF2',b[11],range(1,7),1,7),
        ('Mermas físicas APF2',b[11],range(1,7),3,7),
        ('Mermas valorizadas APF2',b[11],range(1,7),4,7)]
    if c is not None:
        totals.extend([
            ('Preoperativos APF3',c[1],[1,2,3,4,6],2,7),
            ('Inversión APF3',c[2],range(1,7),1,7)])
    for label,t,rows,col,total in totals:
        near('Cálculos',label,sum(num(t[r][col]) for r in rows),num(t[total][col]))
    cv=[row for row in b[23][1:] if row[0].isdigit()]
    near('Cálculos','CVU APF2 suma 15 partidas',sum(num(r[2]) for r in cv),D('712.43'))
    for row in cv:near('Cálculos',f'CV mensual partida {row[0]}',num(row[2])*50,num(row[3]))
    for row in a[3][1:]:
        near('Cálculos',f'APF1 rampa anual año {row[0]}',num(row[1])*12,num(row[2]))
        near('Cálculos',f'APF1 ventas año {row[0]}',num(row[2])*1800,num(row[3]))
    for row in a[4][1:]:
        q=num(row[1]);near('Cálculos',f'APF1 EBITDA mensual {q} u',q*D('1087.57')-D('30242.35'),num(row[3]))
    near('Cálculos','Margen',D('1800')-D('712.43'),D('1087.57'))
    near('Cálculos','PE continuo',D('30531.05')/D('1087.57'),D('28.0727'),D('.0001'))
    near('Cálculos','CT',D('30242.35')+50*D('712.43'),D('65863.85'))
    near('Cálculos','Inversión consolidada',sum(map(D,['27251.17','40655.60','3395.34','65863.85','13000','6632.70'])),D('156798.66'))
    for j,row in enumerate(a[12][1:]):
        area=num(row[2]);rent=num(row[3]);space=min(area/240,D(1))*10
        cost=min((D(4000)/240)/(rent/area),D(1))*10
        near('Localización',f'{row[0]} renta por m2',rent/area,num(row[4]),D('.0001'))
        near('Localización',f'{row[0]} espacio',space,num(a[13][1][j+2]),D('.0001'))
        near('Localización',f'{row[0]} costo',cost,num(a[13][2][j+2]),D('.0001'))
        near('Localización',f'{row[0]} ponderación',space*D('.5')+cost*D('.5'),num(a[13][3][j+2]),D('.0001'))
    for row in b[19][1:-1]:
        basev=num(row[1]);life=num(row[2]);residual=money(basev*D('.1'));dep=money(basev*D('.9')/life)
        near('Depreciación',row[0]+' residual',residual,num(row[3]))
        near('Depreciación',row[0]+' anual',dep,num(row[4]))
        near('Depreciación',row[0]+' mensual',money(dep/12),num(row[5]))
    near('Depreciación','Total anual APF2',sum(num(r[4]) for r in b[19][1:-1]),D('3464.35'))
    for row in (c[0][1:-1] if c is not None else []):
        deductible=min(num(row[4]),money(num(row[1])*(D('.25') if 'informáticos' in row[0] else D('.10'))))
        near('Depreciación',row[0]+' deducible',deductible,num(row[6]))
        near('Depreciación',row[0]+' adición',num(row[4])-deductible,num(row[7]))
    for year,units in enumerate([360,480,600,600,600],1):
        variable=D(units)*D('712.43');fixed=D('362908.20');dep=D('3464.35')
        for title,value,rowindex in [('variable',variable,2),('fijo caja',fixed,3),('depreciación',dep,4),
                                     ('fijo contable',fixed+dep,5),('total',variable+fixed+dep,6),
                                     ('costo medio',money((variable+fixed+dep)/units),7)]:
            near('Costos anuales',f'Año {year} {title}',value,num(b[24][rowindex][year]))
    near('Cálculos','DOP 14 eventos',sum(num(r[4]) for r in b[1][1:-1]),D('1122'))
    base=[r for r in b[2][1:-1] if r[0] not in ('1','7','17')]
    near('Cálculos','DAP base 20 eventos',sum(num(r[3]) for r in base),D('1178'))
    near('Cálculos','DAP recorridos',sum(num(r[4]) for r in base),D('18'))
    near('Cálculos','Carga directa',sum(num(r[3]) for r in b[4][1:-1]),D('1148'))
    near('Cálculos','Horas-persona meta',D('1148')/60*50,D('956.67'))
    check('Cálculos','Capacidad por especialidad',math.floor(200/(210/60))==57)
    near('Cálculos','Ruta crítica',20+max(640,253)+265,D('925'))
    near('Cálculos','Residuos totales',sum(num(r[1]) for r in b[12][1:6]),D('394.2'))
    near('Cálculos','Valorización potencial masa',num(b[12][1][1])+num(b[12][2][1]),D('333'))
    near('Cálculos','Valorización potencial importe',D('548')+D('109.10'),D('657.10'))
    for row in b[7][1:]:
        check('RACI',row[0],sum(bool(re.search(r'\bA\b',x)) for x in row[1:])==1)
    if c is None:
        return
    stress1,stress2=c[3],c[4];balance=D('65863.85');balance_debt=balance;previous=D(0)
    for row,more in zip(stress1[2:],stress2[2:]):
        q=num(row[1]);pct=num(row[2])/100;sales=q*1800;collected=sales*pct+previous;previous=sales*(1-pct)
        pay=money(q*D('712.43')+D('30242.35')+sales*D('.01'));net=collected-pay
        balance+=net;balance_debt+=net-D('985.20')
        for title,value,shown in [('cobros',collected,num(row[4])),('egresos',pay,num(row[5])),
                                  ('operación',net,num(more[1])),('fondo propio',balance,num(more[2])),
                                  ('fondo con deuda',balance_debt,num(more[4]))]:
            near('Liquidez',f'{row[0]} {title}',value,shown)
    balance=D('27251.17');annual_interest=[];interest_sum=D(0);paid_sum=D(0)
    for row in c[11][1:-1]:
        m=int(row[0]);interest=money(balance*D('.015'));payment=D('985.20') if m<36 else balance+interest
        amort=payment-interest;end=balance-amort
        for title,value,col in [('saldo inicial',balance,2),('interés',interest,3),('amortización',amort,4),('cuota',payment,5),('saldo final',end,6)]:
            near('Préstamo',f'Mes {m} {title}',value,num(row[col]))
        annual_interest.append(interest);interest_sum+=interest;paid_sum+=payment;balance=end
    near('Préstamo','Intereses totales',interest_sum,D('8215.81'))
    near('Préstamo','Total cuotas',paid_sum,D('35466.98'))
    near('Préstamo','TEA',((1.015)**12-1)*100,D('19.56'))
    cfrows=c[9][1:];indrows=c[10][1:];scenarios=[[30,40,50,50,50],None,[40,50,55,55,55],[30]*5,[31]*5]
    computed=[]
    for index,(fr,ind,scenario) in enumerate(zip(cfrows,indrows,scenarios)):
        name=fr[0];flows=[num(v) for v in fr[1:]]
        if scenario:
            credit=D(0);model=[-D('156798.66')];pvinc=0.;pvcost=float(D('156798.66'))
            for year,qm in enumerate(scenario,1):
                units=D(qm)*12;sales=units*1800;var=units*D('712.43');fixed=D('362908.20')
                ebitda=sales-var-fixed;rni=ebitda-D('3239.77')
                caused=money(min(max(rni,0),D('82500'))*D('.1')+max(rni-D('82500'),0)*D('.295'))
                pac=sales*D('.01');tax=max(pac,caused-credit);credit=credit+tax-caused
                inc=D('6632.70') if year==1 else D(0);extra=D(0)
                if year==4:extra+=D('4500')
                if index==2 and year==2:extra+=D('3562.15')
                if year==5:inc+=D('81138.97')+(D('3562.15') if index==2 else D(0))
                model.append(money(ebitda-tax-extra+inc))
                pvinc+=float(sales+inc)/(1.12**year)
                pvcost+=float(var+fixed+tax+extra)/(1.12**year)
                if index==0:
                    near('RMT',f'Año {year} IR causado',caused,num(c[5][10][year]))
                    near('RMT',f'Año {year} IR efectivo',tax,-num(c[5][13][year]))
                    for title,value,rowindex in [('ventas',sales,2),('variable',-var,3),('fijo caja',-fixed,4),
                                                 ('EBITDA',ebitda,5),('UAI',ebitda-D('3464.35'),7),
                                                 ('RNI',rni,9),('PAC',pac,11),('crédito',credit,12),
                                                 ('utilidad neta',ebitda-D('3464.35')-caused,14)]:
                        near('Resultados',f'Año {year} {title}',value,num(c[5][rowindex][year]))
            for yr,(got,want) in enumerate(zip(model,flows)):
                near('Flujos',f'{name} año {yr}',got,want)
            near('Indicadores',f'{name} C/B',pvinc/pvcost,num(ind[3]),D('.0001'))
        near('Indicadores',f'{name} VAN',npv(flows,.12),num(ind[1]),D('.02'))
        near('Indicadores',f'{name} TIR',irr(flows)*100,num(ind[2]),D('.01'))
        if index in (0,1,2):
            near('Indicadores',f'{name} PRI simple',pri(flows),num(ind[4]),D('.01'))
            near('Indicadores',f'{name} PRI descontado',pri(flows,.12),num(ind[5]),D('.01'))
        computed.append({'escenario':name,'flujos':[str(v) for v in flows],'VAN':round(npv(flows,.12),2),'TIR_pct':round(irr(flows)*100,2)})
    base_in=648000/1.12+864000/1.12**2+sum(1080000/1.12**y for y in [3,4,5])+6632.70/1.12+81138.97/1.12**5
    mixed_npv=npv([num(x) for x in cfrows[1][1:]],.12)
    near('Indicadores','Base Mixto C/B con aporte neto y deuda anual',base_in/(base_in-mixed_npv),num(indrows[1][3]),D('.0001'))
    cfs=c[8]
    for year in range(6):
        near('Flujos',f'FCE + FFN = FCF año {year}',num(cfs[5][year+1])+num(cfs[9][year+1]),num(cfs[10][year+1]))
    pvquotas=sum(float(num(row[5]))/(1.12**(int(row[0])/12)) for row in c[11][1:-1])
    pvshield=1266.68/1.12**2+317.51/1.12**3
    near('Préstamo','VP cuotas mensuales',pvquotas,D('29925.05'),D('.02'))
    near('Préstamo','VAN incremental de deuda con fechas mensuales',27251.17-pvquotas+pvshield,D('-1438.09'),D('.02'))
    check('Coherencia APF3','Descripción OPEX coincide con CVU de APF2',
          not re.search(r'destajo/apoyo variable|comisión de venta 2\.5%|S/ 45\.00/u',TEXTS[3]),
          '§2.1 cotejado con APF2 §4.2 B: comisión S/50 y transporte final a cargo del comprador')
    check('Coherencia APF3','Decisión temporal coincide con rampa anual base',
          'desde el segundo semestre del Año 1' not in TEXTS[3],
          '§4.3 distingue el umbral constante de la rampa base de 30 u/mes durante el primer año')
    (OUT/'calculos.json').write_text(json.dumps(computed,ensure_ascii=False,indent=2),encoding='utf8')

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--pdf-dir',type=Path);args=parser.parse_args()
    editorial = json.loads((OUT/'apf3_edicion_editorial.json').read_text(encoding='utf8'))
    adverso = editorial.get('tipo') == 'escenario_adverso'
    for n in ((1,2) if adverso else (1,2,3)):
        audit_package(n,args.pdf_dir)
    audit_arithmetic()
    if adverso:
        from validar_apf3_adverso import audit
        document, computed = audit(ROOT,args.pdf_dir,check)
        DOCS.append(document)
        (OUT/'calculos.json').write_text(json.dumps(computed,ensure_ascii=False,indent=2),encoding='utf8')
    summary=dict(Counter(t['estado'] for t in TESTS))
    report={'fecha':'2026-11-15','alcance':'integridad, imágenes, navegación y recálculo del modelo declarado; edición autorizada de APF3 cotejada con respaldo y registro editorial',
            'resumen':summary,'documentos':DOCS,'pruebas':TESTS}
    (OUT/'resultado_validacion.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps({'resumen':summary,'observaciones':[t for t in TESTS if t['estado']!='PASS']},ensure_ascii=False,indent=2))
    return 1 if any(t['estado']=='FAIL' for t in TESTS) else 0

if __name__=='__main__':raise SystemExit(main())
