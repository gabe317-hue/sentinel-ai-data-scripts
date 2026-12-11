# Contratos APP (Alianza Público-Privada) — SAPP

Fuente: Superintendencia de Alianza Público Privada, https://www.sapp.gob.hn (S501, 10-dic-2026).

| Archivo | Qué es |
|---|---|
| `scrape_sapp.py` | Lee ficha y documentación de los 11 proyectos APP publicados por la SAPP. |
| `salida/proyectos.json` | Una fila por proyecto (ficha). |
| `salida/documentos.csv` | Una fila por documento (156), con enlace al PDF. |
| `monitor_sapp.py` | Compara la lista de documentos con la anterior y escribe el aviso (S505). |
| `corredor_turistico/pdf/` | Los 26 PDF del Corredor Turístico (ADASA), copia de respaldo. |
| `corredor_turistico/txt/` | Texto de cada PDF. `*.meta.json` indica si se usó OCR. |

Base de datos (Supabase): tablas `app_proyectos` y `app_documentos`.

**Ojo:** los textos con `ocr: true` vienen de documentos escaneados y pueden tener errores
de lectura (nombres, montos). Verificar siempre contra el PDF antes de citar.
Los decretos 048-2012 y 204-2012 (261 y 590 págs.) no tienen OCR todavía.

Uso: `python3 scrape_sapp.py --descargar corredor_turistico`
(requiere poppler-utils; para OCR, tesseract-ocr y tesseract-ocr-spa).

## Aviso automático (S505)
Cada lunes, `.github/workflows/monitor_sapp.yml` vuelve a leer la SAPP. Si hay documentos nuevos o retirados,
actualiza `salida/` y abre un aviso (issue) en este repositorio. También se puede correr a mano desde la pestaña Actions.
