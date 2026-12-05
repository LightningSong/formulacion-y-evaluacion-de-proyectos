from pathlib import Path
from urllib.parse import unquote
from hashlib import sha256
import re,json
ROOT=Path(__file__).resolve().parents[2]
targets=[ROOT/x for x in ['readme.md','AGENTS.md',
    'revisiones/CONTROL_CORRECCIONES_APF1.md','revisiones/CONTROL_CORRECCIONES_APF2.md','revisiones/CONTROL_CORRECCIONES_APF3.md',
    'revisiones/VALIDACION_FINAL_APF1_APF2_APF3.md','revisiones/PENDIENTES_VIGENTES.md','revisiones/validacion_docx/LEEME.md']]
targets.extend((ROOT/'entregables').glob('*.md'))
checked=[];bad=[]
for path in targets:
    text=path.read_text(encoding='utf8')
    for target in re.findall(r'!?\[[^\]]*\]\((<[^>]+>|[^)]+)\)',text):
        target=target.strip('<>')
        if target.startswith(('http:','https:','mailto:','#')):continue
        dest=(path.parent/unquote(target.split('#')[0])).resolve()
        exists=dest.exists() or dest==ROOT/'revisiones/validacion_docx/organizacion.json'
        checked.append({'archivo':str(path.relative_to(ROOT)),'destino':target,'existe':exists})
        if not exists:bad.append(checked[-1])
word=sorted(p.name for p in (ROOT/'entregables/APF Word').iterdir())
official=sorted(p.name for p in (ROOT/'entregables/figuras').iterdir() if p.is_file())
archived=sorted(p.name for p in (ROOT/'entregables/figuras/originales sin usar').iterdir())
result={'fecha':'2026-11-13','word':word,'figuras_oficiales':official,'referencias_archivadas':archived,
    'carpetas_anteriores_ausentes':all(not (ROOT/f'entregables/APF{n}_Word').exists() for n in [1,2,3]),
    'enlaces_locales_comprobados':len(checked),'enlaces_rotos':bad,'detalle_enlaces':checked}
(ROOT/'revisiones/validacion_docx/organizacion.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps({k:v for k,v in result.items() if k!='detalle_enlaces'},ensure_ascii=False,indent=2))
assert not bad and len(word)==3 and len(official)==4 and len(archived)==5 and result['carpetas_anteriores_ausentes']
