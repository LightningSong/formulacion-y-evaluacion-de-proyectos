"""Cotejo editorial y numérico de la versión aportada por el usuario."""
from decimal import Decimal, ROUND_HALF_UP
from hashlib import sha256
from io import BytesIO
from zipfile import ZipFile
import json
import re

from lxml import etree
from PIL import Image
from pypdf import PdfReader

NS = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
      'm': 'http://schemas.openxmlformats.org/officeDocument/2006/math',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}


def number(value):
    match = re.search(r'[−+\-]?\d+(?:,\d{3})*(?:\.\d+)?', value)
    return Decimal(match.group().replace(',', '').replace('−', '-')) if match else Decimal(0)


def money(value):
    return Decimal(value).quantize(Decimal('.01'), rounding=ROUND_HALF_UP)


def normalized(value):
    return re.sub(r'\s+', ' ', value).strip()


def table_values(root):
    return [[[''.join(c.xpath('.//w:t/text()', namespaces=NS)) for c in row.findall('w:tc', NS)]
             for row in table.findall('w:tr', NS)] for table in root.findall('w:body/w:tbl', NS)]


def financial_benefit_cost(tables):
    """Reconstruye cobros y desembolsos anuales antes de calcular su razón."""
    def vector(table_no, label):
        selected = next(r for r in tables[table_no] if label.casefold() in r[0].casefold())
        return [number(cell) for cell in selected[1:]]

    def present_value(values, rate):
        return sum(value/(1+rate)**year for year,value in enumerate(values))

    sales = vector(11,'Ventas')
    variable = [-v for v in vector(11,'Costos variables')]
    fixed = [-v for v in vector(11,'Costos fijos de caja')]
    deductible = number(tables[3][-1][6])
    loan = number(tables[30][1][2])
    base_extra = vector(19,'IGV recuperado y liquidación')[1:]
    base_investment = vector(19,'Inversión inicial y reposición')
    base_own = -vector(19,'Flujo de caja financiero')[0]
    results = []
    for nominal_rate in (Decimal('.18'),Decimal('.24')):
        monthly_rate = nominal_rate/12
        balance = loan
        regular = money(loan*monthly_rate/(1-(1+monthly_rate)**-36))
        interest_by_year = [Decimal(0)]*5
        payments = [Decimal(0)]*5
        for month in range(1,37):
            interest = money(balance*monthly_rate)
            payment = regular if month < 36 else balance+interest
            balance -= payment-interest
            interest_by_year[(month-1)//12] += interest
            payments[(month-1)//12] += payment
        credit = Decimal(0)
        taxes = []
        for year in range(5):
            income = sales[year]-variable[year]-fixed[year]-deductible-interest_by_year[year]
            caused = money(min(max(income,Decimal(0)),Decimal('82500'))*Decimal('.1')+
                           max(income-Decimal('82500'),Decimal(0))*Decimal('.295'))
            tax = max(sales[year]*Decimal('.01'),caused-credit)
            credit += tax-caused
            taxes.append(tax)
        benefits = [Decimal(0)]+[sales[i]+base_extra[i] for i in range(5)]
        costs = [base_own]+[variable[i]+fixed[i]+taxes[i]+payments[i]-base_investment[i+1]
                            for i in range(5)]
        results.append({'nombre':f'Base mixta TNA {nominal_rate*100:.0f}%',
                        'tasa':Decimal('.12'),'cobros':benefits,'desembolsos':costs,
                        'impuestos':taxes,'cuotas':payments})
    adverse_extra = vector(24,'Adverso: inversión, IGV, reposición y liquidación')[1:]
    fund = vector(22,'Fondo de liquidez constituido / aplicado')
    interest = vector(22,'Intereses')
    amortization = vector(22,'Amortización')
    shield = vector(22,'Escudo fiscal efectivo')
    adverse_sales = vector(15,'Ventas')
    adverse_variable = [-v for v in vector(15,'Costos variables')]
    adverse_fixed = [-v for v in vector(15,'Costos fijos de caja')]
    adverse_taxes = [-v for v in vector(15,'Impuesto pagado en caja')]
    adverse_own = -vector(22,'Flujo de caja financiero')[0]
    benefits = [Decimal(0)]+[adverse_sales[i]+max(adverse_extra[i],Decimal(0))+fund[i+1]
                             for i in range(5)]
    costs = [adverse_own]+[adverse_variable[i]+adverse_fixed[i]+adverse_taxes[i]-
                           shield[i+1]-interest[i+1]-amortization[i+1]-
                           min(adverse_extra[i],Decimal(0)) for i in range(5)]
    results.append({'nombre':'Adverso financiero','tasa':Decimal('.15'),
                    'cobros':benefits,'desembolsos':costs})
    for result in results:
        result['vp_cobros'] = present_value(result['cobros'],result['tasa'])
        result['vp_desembolsos'] = present_value(result['desembolsos'],result['tasa'])
        result['razon'] = result['vp_cobros']/result['vp_desembolsos']
        result['van'] = result['vp_cobros']-result['vp_desembolsos']
    return results


def audit(root_dir, pdf_dir, check, path=None, manifest_path=None):
    output_dir = root_dir/'revisiones/validacion_docx'
    path = path or root_dir/'entregables/APF Word/APF3_Avance_Proyecto_Final_3.docx'
    manifest_path = manifest_path or output_dir/'apf3_edicion_editorial.json'
    manifest = json.loads(manifest_path.read_text(encoding='utf8'))
    scope = 'APF3 adverso'

    def near(label, value, expected, tolerance=Decimal('.02')):
        check(scope, label, abs(Decimal(str(value))-Decimal(str(expected))) <= tolerance,
              f'calculado={value}; documento={expected}; tolerancia={tolerance}')

    def row(table, label):
        return next(r for r in table if label.casefold() in r[0].casefold())

    def vector(table, label):
        return [number(v) for v in row(table, label)[1:]]

    with ZipFile(path) as z:
        check(scope, 'Word correspondiente a la fuente y revisión vigentes',
              sha256(path.read_bytes()).hexdigest() == manifest['sha256_word'])
        check(scope, 'Paquete ZIP íntegro', z.testzip() is None)
        for name in z.namelist():
            if name.endswith(('.xml', '.rels')):
                etree.fromstring(z.read(name))
        root = etree.fromstring(z.read('word/document.xml'))
        actual_tables = table_values(root)
        backup = root_dir/manifest['respaldo']
        check(scope, 'Respaldo del archivo aportado íntegro',
              sha256(backup.read_bytes()).hexdigest() == manifest['sha256_respaldo'])
        with ZipFile(backup) as old_zip:
            old_root = etree.fromstring(old_zip.read('word/document.xml'))
            expected_tables = table_values(old_root)
            cell_changes = manifest.get('cambios_celdas',[])
            coordinates = [(c['tabla'],c['fila'],c['columna']) for c in cell_changes]
            check(scope, 'Cambios de celdas limitados a los tres C/B autorizados',
                  not cell_changes or coordinates == [(23,2,3),(23,3,3),(25,4,3)])
            for change in cell_changes:
                cell = expected_tables[change['tabla']-1][change['fila']]
                check(scope, 'Casilla original de C/B identificada',
                      cell[change['columna']] == change['anterior'] == '—')
                cell[change['columna']] = change['nuevo']
            check(scope, 'Las 32 tablas conservan sus datos y los tres C/B completados',
                  len(actual_tables) == 32 and actual_tables == expected_tables)
            media = {n:sha256(z.read(n)).hexdigest() for n in z.namelist() if n.startswith('word/media/')}
            old_media = {n:sha256(old_zip.read(n)).hexdigest()
                         for n in old_zip.namelist() if n.startswith('word/media/')}
            check(scope, 'Gráficos y logotipo del usuario conservados', media == old_media and len(media) == 4)
            paras = [normalized(''.join(p.xpath('.//w:t/text()', namespaces=NS)))
                     for p in root.findall('w:body/w:p', NS)]
            replacements = {normalized(c['original']):normalized(c['revisado'])
                            for c in manifest['reemplazos']}
            missing = []
            for p in old_root.findall('w:body/w:p', NS):
                style = p.find('w:pPr/w:pStyle', NS)
                if style is not None and style.get('{'+NS['w']+'}val').startswith('TDC'):
                    continue
                original = normalized(''.join(p.xpath('.//w:t/text()', namespaces=NS)))
                if original and replacements.get(original, original) not in paras:
                    missing.append(original[:90])
            check(scope, 'Toda la prosa del usuario se conserva o tiene edición registrada', not missing, str(missing))
        for name in media:
            Image.open(BytesIO(z.read(name))).verify()
        check(scope, 'Todas las imágenes embebidas decodifican', True)
        check(scope, f"Las {len(manifest['reemplazos'])} redacciones autorizadas están presentes",
              all(normalized(c['revisado']) in paras for c in manifest['reemplazos']))
        if manifest.get('adiciones'):
            check(scope, 'Interpretaciones y memoria de cálculo añadidas presentes',
                  all(normalized(p) in paras for p in manifest['adiciones']))
        check(scope, 'Resumen ejecutivo presente y de hasta 180 palabras',
              len(' '.join(manifest['resumen_ejecutivo']).split()) <= 180 and
              all(normalized(s) in paras for s in manifest['resumen_ejecutivo']))
        for letter in 'ABCD':
            check(scope, f'Anexo técnico {letter} conservado', any(p.startswith(f'Anexo {letter}:') for p in paras))
        text = ' '.join(paras)
        check(scope, 'Sin código de edición ni referencias internas prohibidas',
              not re.search(r'Biblia|canónico|\{M\d+\}|\ufffd|Error!|¡Error!', text, re.I))
        check(scope, 'Sin comentarios ni cambios pendientes',
              not root.xpath('.//w:ins|.//w:del|.//w:commentRangeStart', namespaces=NS))
        anchors = set(root.xpath('//w:bookmarkStart/@w:name', namespaces=NS))
        check(scope, 'Anclas del índice válidas',
              set(root.xpath('//w:hyperlink/@w:anchor', namespaces=NS)) <= anchors)
        toc = root.xpath('//w:instrText[contains(text()," TOC ")]/text()', namespaces=NS)
        index = root.xpath('//w:p[w:pPr/w:pStyle[starts-with(@w:val,"TDC")]]', namespaces=NS)
        check(scope, 'Índice automático sin paginación ni relleno',
              len(toc) == 1 and '\\n' in toc[0] and bool(index) and not any(p.xpath(
                  './/w:r/w:tab|.//w:instrText[contains(text(),"PAGEREF")]|'
                  'w:pPr/w:tabs/w:tab[@w:leader="dot"]', namespaces=NS) for p in index))
        tables = {i+1:t for i,t in enumerate(actual_tables)}
        if manifest.get('ajuste_indicadores'):
            calculations = financial_benefit_cost(tables)
            for result, (table_no,row_index,col_index) in zip(
                    calculations,[(23,2,3),(23,3,3),(25,4,3)]):
                near(result['nombre']+' C/B financiero reconstruido',
                     result['razon'],number(tables[table_no][row_index][col_index]),
                     Decimal('.00005'))
                near(result['nombre']+' VP cobros menos VP desembolsos concilia VAN',
                     result['van'],number(tables[table_no][row_index][1]))
                if result['nombre'] in ('Base mixta TNA 18%','Adverso financiero'):
                    source_table = 19 if table_no == 23 else 22
                    financial = vector(tables[source_table],'Flujo de caja financiero')
                    for year,(benefit,cost,shown) in enumerate(zip(
                            result['cobros'],result['desembolsos'],financial)):
                        near(result['nombre']+f' cobros menos pagos año {year}',
                             benefit-cost,shown)
            adjustment = manifest['ajuste_indicadores']
            adjustment_backup = root_dir/adjustment['respaldo']
            check(scope, 'Respaldo previo a completar los indicadores íntegro',
                  sha256(adjustment_backup.read_bytes()).hexdigest() == adjustment['sha256_respaldo'])
        for table_no, rate, grace in [(30, '.015', 0), (31, '.02', 12)]:
            t = tables[table_no]
            balance = number(t[1][2])
            interest_total = payment_total = Decimal(0)
            for r in t[1:-1]:
                month = int(r[0])
                interest = money(balance*Decimal(rate))
                payment = number(r[5])
                near(f'Tabla {table_no}, mes {month}, saldo inicial', balance, number(r[2]))
                near(f'Tabla {table_no}, mes {month}, interés', interest, number(r[3]))
                amortization = payment-interest
                near(f'Tabla {table_no}, mes {month}, amortización', amortization, number(r[4]))
                balance -= amortization
                near(f'Tabla {table_no}, mes {month}, saldo final', balance, number(r[6]))
                if month <= grace:
                    near(f'Tabla {table_no}, mes {month}, gracia sin amortización', amortization, 0)
                interest_total += interest
                payment_total += payment
            near(f'Tabla {table_no}, intereses totales', interest_total, number(t[-1][3]))
            near(f'Tabla {table_no}, cuotas totales', payment_total, number(t[-1][5]))
            near(f'Tabla {table_no}, saldo cancelado', balance, 0)
        for n in (19,22,29):
            economic = vector(tables[n], 'Flujo de caja económico')
            financing = vector(tables[n], 'Flujo de financiamiento neto')
            financial = vector(tables[n], 'Flujo de caja financiero')
            for year, (a,b,c) in enumerate(zip(economic,financing,financial)):
                near(f'Tabla {n}, FCE + FFN = FCF, año {year}', a+b, c)

        def npv(values, rate):
            return sum(float(v)/(1+rate)**i for i,v in enumerate(values))

        def irr(values):
            low, high = 0., 2.
            for _ in range(150):
                mid = (low+high)/2
                if npv(values,mid)>0:
                    low = mid
                else:
                    high = mid
            return (low+high)/2

        scenarios = [
            ('Base económico',19,'Flujo de caja económico',.12,'441834.96','69.44'),
            ('Base mixto anual',19,'Flujo de caja financiero',.12,'441926.66','75.38'),
            ('Adverso económico',22,'Flujo de caja económico',.15,'-16257.55','12.95'),
            ('Adverso económico al 12%',22,'Flujo de caja económico',.12,'8084.65','12.95'),
            ('Adverso financiero',22,'Flujo de caja financiero',.15,'-41461.31','8.40'),
            ('Mitigado económico',29,'Flujo de caja económico',.15,'154203.66','34.64'),
            ('Mitigado financiero',29,'Flujo de caja financiero',.15,'151970.53',None),
        ]
        computed = []
        for name, n, label, rate, expected_npv, expected_irr in scenarios:
            values = vector(tables[n],label)
            near(f'{name}, VAN', npv(values,rate), Decimal(expected_npv), Decimal('.03'))
            if expected_irr:
                near(f'{name}, TIR', irr(values)*100, Decimal(expected_irr), Decimal('.01'))
            computed.append({'escenario':name,'tasa':rate,'flujos':[str(v) for v in values],
                             'VAN':round(npv(values,rate),2),'TIR_pct':round(irr(values)*100,2)})
        cash = tables[32][1:]
        balance = Decimal('70543.56')
        covered = balance+Decimal('66500')
        previous = Decimal(0)
        for r in cash:
            month = int(r[0])
            quantity = Decimal(24 if month<=12 else 32)
            pct = [Decimal(p) for p in ('.5','.5','.4','.7','.85','.9')][month-1] if month<=6 else Decimal('.9')
            sales = quantity*1800
            collected = sales*pct+previous
            previous = sales*(1-pct)
            paid = quantity*Decimal('804.82')+Decimal('30302.56')+sales*Decimal('.01')
            debt = number(tables[31][month][5])
            credit = Decimal('7334.33') if month==1 else Decimal(0)
            balance += collected-paid+credit
            covered += collected-paid+credit-debt
            near(f'Tesorería mes {month}, cobros',collected,number(r[2]))
            near(f'Tesorería mes {month}, pagos',-paid,number(r[3]))
            near(f'Tesorería mes {month}, saldo sin deuda',balance,number(r[5]))
            near(f'Tesorería mes {month}, saldo con cobertura',covered,number(r[6]))
        near('Saldo mínimo con cobertura de los primeros 24 meses',
             min(number(r[6]) for r in cash),Decimal('10035.13'))
        doc = {'apf':3,'archivo':str(path),'sha256':sha256(path.read_bytes()).hexdigest(),
               'tablas_word':32,'figuras':3,'imagenes':media,'fuente':'escenario adverso aportado por el usuario'}
        if pdf_dir:
            reader = PdfReader(pdf_dir/'apf3.pdf')
            pages = [p.extract_text() or '' for p in reader.pages]
            check(scope, 'PDF sin errores de campos', not any(re.search(r'Error!|¡Error!',t) for t in pages))
            check(scope, 'PDF sin páginas vacías', all(len(t.strip()) > 20 for t in pages))
            check(scope, 'Paginación de la revisión vigente', len(pages) == manifest['paginas'],str(len(pages)))
            doc['paginas'] = len(pages)
        return doc, computed
