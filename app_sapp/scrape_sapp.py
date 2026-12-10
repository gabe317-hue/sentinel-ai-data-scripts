#!/usr/bin/env python3
"""
SENTINEL-AI — Contratos APP (Alianza Público-Privada) desde la SAPP
====================================================================
Fuente: Superintendencia de Alianza Público Privada (www.sapp.gob.hn).
Lee la ficha y la página de documentación de cada proyecto APP y genera:

  app_sapp/salida/proyectos.json     una fila por proyecto (ficha)
  app_sapp/salida/documentos.csv     una fila por documento (sección, título, URL del PDF)

Con --descargar <clave> también baja los PDF de ese proyecto a
app_sapp/<clave>/pdf/ y extrae el texto a app_sapp/<clave>/txt/
(pdftotext; si el PDF es escaneado usa OCR con tesseract -l spa).

Uso:
  python3 scrape_sapp.py                         # solo índice de todos los proyectos
  python3 scrape_sapp.py --descargar corredor_turistico

Requisitos: python3, curl, poppler-utils (pdftotext, pdftoppm, pdfinfo);
para OCR: tesseract-ocr + tesseract-ocr-spa.
Creado S501 (2026-12-10).
"""
import csv, hashlib, html, json, os, re, subprocess, sys, urllib.parse

BASE = 'https://www.sapp.gob.hn/'
AQUI = os.path.dirname(os.path.abspath(__file__))
SALIDA = os.path.join(AQUI, 'salida')

# clave: (nombre, sector, estado, [páginas candidatas: ficha y documentación])
PROYECTOS = {
    'corredor_turistico':  ('Corredor Turístico El Progreso-Tela y tramos SPS-El Progreso y La Barca-El Progreso', 'Vial', 'Finalizado', ['corredorlogístico', 'corredorlogisticoturistico']),
    'aeropuertos_intl':    ('Aeropuertos Internacionales (Toncontín, Golosón, Ramón Villeda Morales, Juan Manuel Gálvez)', 'Aeroportuaria', 'Finalizado', ['internacionales', 'aero']),
    'eeh':                 ('Empresa Energía Honduras (recuperación de pérdidas ENEE)', 'Energía', 'Finalizado', ['eeh', 'eehdocumentos']),
    'corredor_logistico':  ('Corredor Logístico', 'Vial', 'Activo', ['corredor-logístico']),
    'corredor_lenca':      ('Corredor Lenca', 'Vial', 'Activo', ['corredorlenca', 'corredorlenca-1']),
    'siglo_xxi':           ('Siglo XXI', 'Urbana', 'Activo', ['siglo21', 'siglo21-1']),
    'centro_civico':       ('Centro Cívico Gubernamental', 'Urbana', 'Activo', ['centrocivicogubernamental', 'centrocivicogubernamental-1']),
    'la_lima':             ('La Lima', 'Urbana', 'Activo', ['lalima', 'lalimamiciudad']),
    'palmerola':           ('Aeropuerto Internacional Palmerola', 'Aeroportuaria', 'Activo', ['palmerola', 'palmerolaairport']),
    'contenedores_pc':     ('Terminal de Contenedores y Carga General de Puerto Cortés', 'Portuaria', 'Activo', ['contenedores', 'contenedoresycarga']),
    'graneles_pc':         ('Terminal de Graneles Sólidos de Puerto Cortés', 'Portuaria', 'Activo', ['graneles', 'granelessolidos']),
}
CAMPOS_FICHA = ['CONCESIONARIO', 'INTEGRANTES DEL CONSORCIO', 'CONCEDENTE', 'SUPERVISOR',
                'MONTO DE INVERSIÓN', 'MONTO DE INVERSION', 'PLAZO', 'FECHA DE FIRMA', 'OBJETIVO DEL PROYECTO']


def bajar(url, destino=None):
    url = urllib.parse.quote(url, safe=':/?&=%#')
    args = ['curl', '-s', '-L', '-m', '180', '--retry', '3', url]
    if destino:
        subprocess.run(args + ['-o', destino], check=True)
        return None
    return subprocess.run(args, capture_output=True, check=True).stdout.decode('utf-8', 'ignore')


def textos(pagina):
    """Lista ordenada de ('txt', texto) y ('pdf', url) en el cuerpo de la página."""
    t = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', pagina, flags=re.S)
    out = []
    for url, txt in re.findall(r'href="(https://www\.sapp\.gob\.hn/_files/ugd/[^"]+?\.pdf)"|>([^<>]{3,})<', t):
        if url:
            out.append(('pdf', url))
        else:
            x = html.unescape(txt).strip()
            if x and x != 'Descargar':
                out.append(('txt', x))
    # Recortar el menú (todo hasta "Use tab ...") y el pie de página
    i = max([k for k, (tp, x) in enumerate(out) if tp == 'txt' and x.startswith('Use tab')] + [-1])
    out = out[i + 1:]
    j = next((k for k, (tp, x) in enumerate(out) if tp == 'txt' and x.startswith('Copyright')), len(out))
    return out[:j]


def documentos(items):
    """Agrupa textos previos a cada PDF: sección (título corto en minúsculas), título y descripción."""
    docs, buf, seccion = [], [], ''
    for tp, x in items:
        if tp == 'txt':
            buf.append(x)
            continue
        # buf = [..., (sección), TÍTULO, (descripción)]
        tit_i = next((k for k, b in enumerate(buf) if b.upper() == b and re.search('[A-ZÁÉÍÓÚÑ]', b) and k >= len(buf) - 2), max(len(buf) - 2, 0))
        for b in buf[:tit_i]:
            if len(b) < 40 and not b.startswith('Documentaci'):
                seccion = b
        titulo = buf[tit_i] if buf else ''
        desc = ' '.join(buf[tit_i + 1:])
        if x not in [d['url_pdf'] for d in docs]:
            docs.append({'seccion': seccion, 'titulo': titulo, 'descripcion': desc, 'url_pdf': x})
        buf = []
    return docs


def ficha(items):
    """Campos de la ficha: cada etiqueta toma las líneas siguientes hasta la próxima etiqueta."""
    txt = [x for tp, x in items if tp == 'txt']
    f, k = {}, 0
    etiq = lambda x: x.upper().rstrip(':') in CAMPOS_FICHA
    while k < len(txt):
        if etiq(txt[k]):
            j, vals = k + 1, []
            while j < len(txt) and not etiq(txt[j]) and len(vals) < 8 and not txt[j].startswith('Documentaci'):
                vals.append(txt[j].strip(' •'))
                j += 1
            f[txt[k].upper().rstrip(':').replace('Ó', 'O')] = ' | '.join(v for v in vals if v)
            k = j
        else:
            k += 1
    return f


def extraer_texto(pdf, txt):
    r = subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True)
    t = r.stdout.decode('utf-8', 'ignore')
    paginas = int((re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True).stdout.decode('utf-8', 'ignore')) or [0, 0])[1])
    ocr = False
    if len(t.split()) < 30 * max(paginas, 1) and paginas <= 120:   # escaneado: OCR (máx. 120 págs.)
        tmp = txt + '.png.d'
        os.makedirs(tmp, exist_ok=True)
        subprocess.run(['pdftoppm', '-r', '200', '-gray', '-png', pdf, os.path.join(tmp, 'p')], capture_output=True)
        partes = []
        for png in sorted(os.listdir(tmp)):
            partes.append(subprocess.run(['tesseract', os.path.join(tmp, png), '-', '-l', 'spa'], capture_output=True).stdout.decode('utf-8', 'ignore'))
            os.remove(os.path.join(tmp, png))
        os.rmdir(tmp)
        t, ocr = '\n\f'.join(partes), True
    open(txt, 'w', encoding='utf-8').write(t)
    return paginas, ocr, len(t.split())


def main():
    descargar = sys.argv[sys.argv.index('--descargar') + 1:] if '--descargar' in sys.argv else []
    os.makedirs(SALIDA, exist_ok=True)
    proyectos, filas = [], []
    for clave, (nombre, sector, estado, slugs) in PROYECTOS.items():
        fic, docs, pag_docs = {}, [], ''
        for s in slugs:
            items = textos(bajar(BASE + s))
            fic.update(ficha(items))
            d = documentos(items)
            if len(d) >= 2:   # una página con 1 solo PDF es ficha (p. ej. tarifas), no documentación
                docs, pag_docs = d, BASE + s
        proyectos.append({'clave': clave, 'nombre': nombre, 'sector': sector, 'estado_sapp': estado,
                          'url_documentacion': pag_docs, 'ficha': fic, 'n_documentos': len(docs)})
        print(f'{clave}: {len(docs)} documentos', file=sys.stderr)
        for n, d in enumerate(docs, 1):
            d.update({'proyecto': clave, 'orden': n})
            if clave in descargar:
                base = os.path.join(AQUI, clave)
                os.makedirs(os.path.join(base, 'pdf'), exist_ok=True)
                os.makedirs(os.path.join(base, 'txt'), exist_ok=True)
                nom = f'{n:02d}_' + re.sub(r'[^a-z0-9]+', '_', d['titulo'].lower())[:50].strip('_')
                pdf = os.path.join(base, 'pdf', nom + '.pdf')
                if not os.path.exists(pdf):
                    bajar(d['url_pdf'], pdf)
                d['archivo'] = f'{clave}/pdf/{nom}.pdf'
                d['sha256'] = hashlib.sha256(open(pdf, 'rb').read()).hexdigest()
                txt = os.path.join(base, 'txt', nom + '.txt')
                meta = txt + '.meta.json'
                if not os.path.exists(meta):   # no repetir OCR si ya se extrajo
                    json.dump(dict(zip(('paginas', 'ocr', 'palabras'), extraer_texto(pdf, txt))), open(meta, 'w'))
                d.update(json.load(open(meta)))
                print(f'  {nom}: {d["paginas"]} págs, ocr={d["ocr"]}', file=sys.stderr)
            filas.append(d)
    json.dump(proyectos, open(os.path.join(SALIDA, 'proyectos.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    cols = ['proyecto', 'orden', 'seccion', 'titulo', 'descripcion', 'url_pdf', 'archivo', 'sha256', 'paginas', 'ocr', 'palabras']
    with open(os.path.join(SALIDA, 'documentos.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction='ignore')
        w.writeheader()
        w.writerows(filas)


if __name__ == '__main__':
    main()
