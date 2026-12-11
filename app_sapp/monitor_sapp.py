#!/usr/bin/env python3
"""S505 — Aviso de documentos nuevos en la SAPP.

Compara salida/documentos.csv (recién generado por scrape_sapp.py) con la
versión anterior (salida/documentos_anterior.csv). Escribe salida/aviso.md con
los documentos nuevos o retirados y sale con código 0 siempre; imprime
'CAMBIOS=1' o 'CAMBIOS=0' para el workflow.
"""
import csv, os, sys

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'salida')

def leer(nombre):
    ruta = os.path.join(BASE, nombre)
    if not os.path.exists(ruta):
        return {}
    with open(ruta, encoding='utf-8') as f:
        return {(r['proyecto'], r['url_pdf']): r for r in csv.DictReader(f)}

antes, ahora = leer('documentos_anterior.csv'), leer('documentos.csv')
if not ahora:
    print('CAMBIOS=0'); sys.exit(0)  # la SAPP no respondió: no avisar
nuevos = [ahora[k] for k in ahora if k not in antes]
retirados = [antes[k] for k in antes if k not in ahora]

lineas = []
if nuevos:
    lineas.append(f'## Documentos nuevos ({len(nuevos)})\n')
    lineas += [f"- **{r['proyecto']}** · {r['seccion']} · [{r['titulo']}]({r['url_pdf']})" for r in nuevos]
if retirados:
    lineas.append(f'\n## Documentos retirados del sitio ({len(retirados)})\n')
    lineas += [f"- **{r['proyecto']}** · {r['seccion']} · {r['titulo']} ({r['url_pdf']})" for r in retirados]
with open(os.path.join(BASE, 'aviso.md'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(lineas) + '\n\nFuente: https://www.sapp.gob.hn\n')
print('CAMBIOS=' + ('1' if lineas else '0'))
