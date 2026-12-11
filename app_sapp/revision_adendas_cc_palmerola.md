# Revisión de adendas: Centro Cívico y Palmerola (S505, 11-dic-2026)

Método igual al Corredor Turístico: quién firmó cada cambio al contrato y cuánto suma el Estado.
Textos en `centro_civico/txt/` y `palmerola/txt/` (casi todos con OCR: verificar nombres y montos contra el PDF en sapp.gob.hn).
Los PDF no se guardan en el repo (381 MB); se descargan con `python3 scrape_sapp.py --descargar <proyecto>`.

## Centro Cívico Gubernamental (concesionario DOIH, fiduciario Banco LAFISE)
| Adenda | Fecha | Qué cambia | Monto (US$) | Firmantes que se leen |
|---|---|---|---|---|
| 1 | 26-?-2016/17 (OCR ilegible) | Amplía hitos de obra, prorroga el contrato y agrega la obra "Cuerpo Bajo D" | 14.0M | Rocío Tábora (Finanzas), Lizzeth Villatoro (LAFISE), DOIH, COALIANZA |
| 2 | (sin fecha legible) | Presupuesto del Cuerpo Bajo D (incluye helipuerto 24x24 US$0.71M) | 17.96M | — |
| 3 | (sin fecha legible) | Amplía hitos de obra | — | Rocío Tábora (Finanzas), Zonia Morales (COALIANZA) |
| 4 | 8-ene-2021 | Amplía hitos por "evento eximente" (COVID, 18-mar-2020) | — | Jorge F. Moguel (DOIH), Marco A. Midence Milla |
| 5 | 24-sep-2021 | Readecuaciones del Cuerpo Bajo D | 3.25M | Moguel (DOIH), Luis F. Mata (Finanzas) |
| 6 | 13-mar-2024 | Más readecuaciones del Cuerpo Bajo D | 1.11M | Moguel (DOIH), Rosa E. Rivera |

**Total de adendas 2+5+6 según el propio documento: US$22.3M** adicionales al contrato.
El Cuerpo Bajo D se agregó por adenda (no por licitación) y siguió creciendo en 2021 y 2024.

## Aeropuerto de Palmerola (concesionario Palmerola International Airport, PIA)
| Documento | Fecha | Qué cambia | Firmantes que se leen |
|---|---|---|---|
| Modificación 1 (decreto) | — | Autoriza al Estado a financiar hasta **US$76.1M** vía fideicomiso | Congreso |
| Acuerdo 1 | 19-sep-2016 | Aprueba la "Opción B alterna" de mejoras con adenda al modelo financiero; canon extra de 8% sobre ingresos comerciales | **Roberto Ordóñez (INSEP)**, PIA |
| Modificación 3 (decreto) | 29-may-2019 | Ratifica cambios | Juan Orlando Hernández (presidente), Roberto Pineda (INSEP) |
| Acuerdo 3 (decreto) | 3/4-dic-2019 | Amplía el plazo de la concesión (operación y mantenimiento, 5 años) | Juan Orlando Hernández, Roberto Pineda (INSEP) |
| Acuerdo 4 | 9-feb-2021 | Cambia el calendario del cofinanciamiento del Estado: **US$22.85M** al fideicomiso | INSEP, Lenir Pérez Solís (PIA) |
| Acuerdo 5 | 5-may-2021 | Cambia la cláusula 6 (plazos) | INSEP, Lenir Pérez Solís (PIA) |
| Acuerdo 6 | 26-ene-2022 | Agrega 25 meses (COVID, huracanes, apertura anticipada PCM-099-2021); obras hasta 9-sep-2022 | INSEP, PIA |

## Hallazgos
- **Roberto Ordóñez** (denunciado por la PGR en el Corredor Turístico) también firmó por INSEP el Acuerdo 1 de Palmerola (2016), que cambió el modelo financiero.
- Palmerola: el Estado se obligó a cofinanciar hasta US$76.1M; el calendario se movió por acuerdo en 2021.
- Centro Cívico: obra adicional de US$22.3M agregada por adendas.
- En Sentinel: TECNISA (garante de cumplimiento del Cuerpo Bajo D) tiene ~L48M en alertas (hasta ALTA); DOIH, alertas menores (L0.6M). Coincidencia por nombre: confirmar RTN.

## Errores del sitio SAPP
- Palmerola: "Modificación 2" y "Acuerdo 2" son el mismo PDF (contenido del Acuerdo 1).
- Centro Cívico: el PDF "Otros" (17) es demasiado grande y sin texto.
