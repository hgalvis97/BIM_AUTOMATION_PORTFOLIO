# Project 11 — BIM Data Pipeline & Analytics

**Development Plan v4.0** | 2026-12-11 | **Status: PLANNED**
**Branch propuesta:** `feature/11-bim-data-pipeline`
**Entorno:** Python 3 externo, SQLite, Power BI Desktop en Windows, VS Code, Git/GitHub. Revit 2024.3/pyRevit son fuentes de datos, no runtime del ETL.

> Este es un plan de implementación y aprendizaje, no un registro de funcionalidades ejecutadas. Las reglas, fixtures y nombres de carpeta son propuestas; validar el repositorio y los overloads de API al iniciar.

## 1. Business case and objective

Los CSV de auditorías y contenido aislados dificultan detectar tendencias, medir cobertura y garantizar datos consistentes para análisis o futuras aplicaciones AI.

**Goal:** Crear ETL reproducible en Python 3, almacenar auditorías y revisiones en SQLite y producir un dashboard Power BI basado en datos verificables.

**User:** BIM Coordinator / VDC Specialist / BIM Content Manager (caso de uso ilustrativo). El valor se medirá con resultados reproducibles, no con promesas de ahorro.

## 2. MVP scope and exclusions

Ingestión de CSV/manifest versionados, validación de campos y referencias, normalización, deduplicación, almacenamiento histórico SQLite, export de tablas analíticas CSV y dashboard Power BI mediante Power Query. Usar CSV como puente reproducible sin requerir driver SQLite; ODBC es opcional si se valida. Sin Fabric, cloud, IFC o agentes AI en MVP. El dashboard no mide calidad geométrica ni representa estándares reales de una empresa.

**Advanced backlog (fuera de Definition of Done del MVP):** Integración de 03 cantidades y 04 QA, IFC, APIs, incremental ingestion, Fabric o RAG/AI con gobernanza, permisos y caso de uso comprobado.

## 3. Test environment and prerequisites

Instalar Python 3 externo y Power BI Desktop en Windows; preparar exportaciones 05, 08, 10 con dos corridas de auditoría, un hash actualizado y errores deliberados. Mientras no existan salidas reales, usar fixtures sintéticos claramente etiquetados con los mismos contratos. Definir diccionario de datos, granularidad, claves y criterios de cuarentena. No depender de paquetes CPython en IronPython.

El primer paso local es verificar versión y ruta del entorno, crear copias de prueba y registrar baseline esperado. Los fixtures CSV/JSON se pueden versionar; los archivos Revit y datos privados no. No avanzar a escritura sobre modelos de producción.

## 4. Repository layout and architecture

Estructura propuesta; adaptar al árbol existente sin alterar otros proyectos. Los nombres de módulos pueden prefijarse para evitar colisiones entre extensiones.

```text
11-bim-data-pipeline/
  README.md
  src/                           # Python 3 CLI and modules
  sql/                           # DDL and analytical queries
  config/                        # schemas and mappings
  examples/                      # synthetic CSV/JSON
  tests/                         # unittest and BI acceptance plan
  powerbi/                       # PBIX if shareable, model/measure documentation
  screenshots/                   # verified evidence
  outputs/                       # generated DB/CSV; local, ignored
```

`src/cli.py` coordina; `ingest.py` lee manifest/CSV; `validate.py` comprueba versión, campos, tipos, claves y referencias; `db.py` crea tablas, FK (PRAGMA foreign_keys=ON), UNIQUE y transacciones; `transform.py` normaliza; `export_bi.py` genera tablas CSV; `sql/` contiene DDL y queries; `powerbi/` documentación del modelo y PBIX si es publicable. Idempotencia por audit_run_id + source identity y checksum; si mismo run_id tiene payload distinto, rechazar en lugar de sobrescribir. Cuarentena por batch inválido o registros según integridad; documentar política, no descartar filas sin log. No usar transacciones Revit.

## 5. Input/output data contracts

Modelo propuesto: `library_file(library_id,file_id,relative_path)`; `content_revision(file_id,content_hash,revision_label)`; `audit_run(audit_run_id,source_kind,standard_version,started_utc,manifest_hash)`; `family_audit(audit_run_id,file_id,content_hash,scan_status)`; `finding(audit_run_id,source_kind,target_key,rule_id,result,severity,...)` con clave que incluya identidad de archivo/documento; `template_audit(audit_run_id,document_key,...)`; `approval(file_id,content_hash,approval_status,...)`; `load_event(event_id,file_id,content_hash,status,...)`; `ingest_log` y `quarantine`. Usar claves compuestas o surrogate keys con restricciones naturales; no mezclar granularidad de reglas, tipos y archivos. CSV BI: dimensiones de fecha, archivo/revisión, regla y estándar; hechos de hallazgos y corridas/cargas. Fechas ISO UTC; null explícito; sin identificadores personales. Historial conserva ambas corridas aunque hash sea igual.

Contratos v1 propuestos: congelar header, tipos, claves, reglas de null y ejemplos al cerrar M01; cambios incompatibles requieren nueva versión y nota de migración. Para CSV, documentar encoding, quoting, delimitador y formato numérico. Evitar rutas absolutas, secretos y datos de empleador.

## Working agreement and source control

- Repositorio canónico: https://github.com/hgalvis97/BIM_AUTOMATION_PORTFOLIO. Revisar árbol y SHA de `main` al iniciar; no asumir nombre real de 04 ni pruebas de 03/04. No cambiar proyectos 01–04.
- El plan global se conserva privado en ChatGPT o localmente fuera de Git. El plan individual puede usarse como contexto para Codex; si se publica un `PLAN.md`, debe ser solo técnico y sanitizado, sin mensajes privados ni datos de empleador.
- Una rama por proyecto desde una base común: `feature/{folder}`. Trabajar únicamente en la carpeta asignada; cambios al README raíz, `.gitignore` o contratos compartidos se coordinan en una rama de integración separada. No modificar ni fusionar remoto sin autorización.
- Codex Cloud puede implementar lógica pura, fixtures, UI y wrappers Revit, revisar API y ejecutar pruebas compatibles con su entorno. No puede certificar resultados de Revit/pyRevit sin un entorno Windows con Revit disponible y probado. Etiquetar `IMPLEMENTED / STATIC_CHECKED / PURE_TESTED / REVIT_TESTED / PUBLISHED` como estados distintos. Para 11, usar `BI_TESTED` por separado.
- En local: obtener rama (`git fetch origin` y `git switch` a la rama local o tracking correspondiente), comprobar `git status`, probar cada commit/milestone en Revit, corregir y documentar. Para inspeccionar hitos anteriores usar `git switch --detach <sha>` o worktree separado; no desarrollar accidentalmente en detached HEAD. Conservar commits de milestones; no squash si se necesita su trazabilidad en `main`.
- Build → Test → Commit → Document → Learn. Codex puede adelantar código de hitos y proyectos independientes contra contratos/fixtures, pero las pruebas de integración y aceptación deben ocurrir en orden de dependencias. No convertir una prueba simulada en evidencia de Revit.
- Español para explicación y plan privado; inglés para código, comentarios, UI, README y nombres de pruebas. Un solo entrypoint; no dependencias CPython dentro del runtime IronPython sin verificación.

## 6. Development milestones

Cada milestone tiene dos estados independientes: implementación y verificación. Los commits se pueden preparar en Cloud; la evidencia de ejecución se agrega localmente. Los seis milestones son acumulativos y los hitos opcionales quedan fuera del MVP.

### M01 — Data contracts and fixtures

- **Build:** Definir mapping de manifests y columnas, granularidad, PK/FK y diccionario; generar dos corridas sintéticas reproducibles.
- **Test:** Validar datos de ejemplo, claves y totales esperados a mano.
- **Acceptance:** Contratos de entrada identificados, dataset sintético etiquetado, fixtures con negativos.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`11-m01-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p11): define BIM analytics data contracts`

### M02 — Ingestion and data quality

- **Build:** Implementar parsing CSV/JSON, schema validation, normalización y quarantine; pruebas unittest con stdlib.
- **Test:** Columnas faltantes, encoding, valores inválidos, GUID/clave duplicada, FK ausente.
- **Acceptance:** Errores con razón y filas/archivos rastreables; sin coerciones silenciosas.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`11-m02-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p11): validate and ingest BIM exports`

### M03 — SQLite persistence and idempotence

- **Build:** Crear DDL y transacciones; insertar revisiones, corridas y hallazgos; verificar reingestión y conflictos de run_id.
- **Test:** Cargar dos corridas; repetir primera; simular fallo a mitad y payload distinto con mismo ID.
- **Acceptance:** Sin duplicados tras reingesta, historial conservado y rollback DB verificado.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`11-m03-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p11): persist versioned audit history in SQLite`

### M04 — Analytical SQL and BI exports

- **Build:** Construir queries de cumplimiento/cobertura/completitud y métricas de inventario; exportar CSV analíticos.
- **Test:** Conciliar totales por corrida y categoría con SQL manual y fixture; casos sin evaluaciones.
- **Acceptance:** Denominadores correctos, null cuando no hay evaluaciones, sin double counting.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`11-m04-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p11): export reconciled analytical datasets`

### M05 — Power BI model and dashboard

- **Build:** Importar CSV con Power Query, tipos y relaciones 1:*; crear medidas DAX, páginas Overview, Family Quality y Template Standards.
- **Test:** Actualizar con segunda corrida; filtros por versión/categoría; comparar KPIs con SQL.
- **Acceptance:** Dashboard reproduce totales y tendencias; no suma snapshots como inventario actual.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`11-m05-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p11): build Power BI audit analytics`

### M06 — Acceptance and checkpoint 04

- **Build:** Probar pipeline desde cero, documentar comandos y refresh manual, medir tiempos y preparar demo integral. Sustituir fixture por al menos una exportación real sanitizada cuando disponible.
- **Test:** Suite completa, reconciliación SQL/BI y trazabilidad de filas; distinguir prueba real y sintética.
- **Acceptance:** ETL reproducible y dashboard verificado localmente; README y evidencia. Integración real pendiente se etiqueta si no existe.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`11-m06-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `docs(p11): publish BIM analytics pipeline and demo`

## 7. Test matrix

| ID | Scenario | Expected outcome | Actual status |
|---|---|---|---|
| P11-T01 | Dos corridas válidas | Historial y claves correctas | NOT RUN |
| P11-T02 | CSV malformado/versión desconocida | Cuarentena con motivo | NOT RUN |
| P11-T03 | Duplicado de clave o FK inválida | Sin filas huérfanas ni duplicados | NOT RUN |
| P11-T04 | Reingestión idéntica | Conteos sin cambio | NOT RUN |
| P11-T05 | Mismo run_id con payload distinto | Conflicto, no overwrite | NOT RUN |
| P11-T06 | Fallo inducido en carga | Rollback DB y log de error | NOT RUN |
| P11-T07 | Sin reglas evaluadas y tipos repetidos | KPI nulo y granularidad correcta | NOT RUN |
| P11-T08 | Refresh BI y conciliación SQL | Totales, filtros e histórico coinciden | NOT RUN |

Para cada prueba registrar: fecha, entorno, SHA, fixture y versión de esquema, pasos, expected, actual, PASS/FAIL/NOT RUN, evidencia y issue asociado. Para fallos inducidos, documentar mecanismo de prueba que no llegue a código de producción. Para writes comprobar originales y copias independientemente; no confundir rollback transaccional con recuperar archivos guardados.

## 8. Metrics and portfolio evidence

Completitud = valores presentes / valores requeridos evaluables; cumplimiento = PASS / (PASS+FAIL/MISSING/MISMATCH según fuente); cobertura = evaluados / aplicables conocidos, reportar desconocidos aparte; error rate = registros rechazados / recibidos; inventario actual = último snapshot seleccionado, no suma histórica. Mostrar numerador/denominador y versión de estándar; tiempo de ingestión/refresh.

Medir en la misma muestra y bajo condiciones comparables. Registrar preparación, operación y revisión humana por separado; indicar tamaño de muestra y limitaciones. Si no existe medición manual, no presentar una estimación como dato real. Publicar solo resultados sanitizados.

**Deliverables:** README en inglés, código completo, configuración y fixture de ejemplo, diccionario de datos, instrucciones de instalación/ejecución, screenshots incrementales, matriz de pruebas, reporte de resultados y demo breve de 1–3 minutos. Si una capacidad no se verificó, marcarla explícitamente.

## 9. Definition of Done

- [ ] MVP implementado y ejecución reproducible desde README.
- [ ] Contratos y ejemplos versionados; pruebas puras ejecutadas donde aplican.
- [ ] Casos críticos de la matriz ejecutados en el entorno objetivo; fallos críticos resueltos. Cualquier caso no ejecutado se declara como limitación, sin asumir cobertura.
- [ ] Evidencia de no modificación de fuentes o de transacciones, rollback y copia verificada, según alcance.
- [ ] Reporte y métricas reconciliados con baseline manual/fixture.
- [ ] README y demo describen alcance comprobado, no producción certificada.
- [ ] Commits significativos, revisión de diff y publicación autorizada.
- [ ] Handoff con SHA, paths, esquemas, pruebas y limitaciones registrado en contexto privado.

## 10. Handoff and checkpoint

Checkpoint 04: demo de flujo 05/06/07, 08/09, 10/11; resumen de competencias, resultados reales y próximos gaps. No afirmar AI readiness plena ni producción certificada.

**Transfer template:** project/status; branch & SHA; actual paths; installed environment; implemented features; tests executed + evidence; limitations; API lessons; exported schemas + fixture location; next-project dependencies; decisions pending.

## 11. Technical references and learning agenda

- https://www.sqlite.org/docs.html
- https://docs.python.org/3/library/sqlite3.html
- https://learn.microsoft.com/power-bi/
- https://learn.microsoft.com/power-query/connectors/odbc
- https://docs.pyrevitlabs.io/ (cuando aplique)

Consultar documentación de la versión 2024 y confirmar firmas en Revit local; las referencias no garantizan compatibilidad de todos los overloads. Después de cada milestone, explicar el flujo, revisar clases utilizadas, justificar decisiones de seguridad y anotar una lección que puedas explicar en entrevista.

## 12. Starter prompts

### ChatGPT — dedicated project

> Iniciemos **Project 11 — BIM Data Pipeline & Analytics**. Usa este plan, el roadmap maestro v4 y el contexto histórico del portafolio. Los proyectos 01–04 ya fueron desarrollados según mi actualización. Revisa el repo y la carpeta propuesta antes de afirmar su estado. Entorno: Python 3 externo, SQLite, Power BI Desktop en Windows, VS Code, Git/GitHub. Revit 2024.3/pyRevit son fuentes de datos, no runtime del ETL. Empieza por M01; diferencia código implementado de pruebas reales. Explica en español; código, comentarios, UI y README en inglés. Trabaja con bloques completos y milestones comprobables. No modifiques otros proyectos ni publiques cambios sin mi autorización. Al finalizar, prepara el handoff y el checkpoint que corresponda.

### Codex Cloud — implementation task

> Implement Project 11 — BIM Data Pipeline & Analytics from this plan on its dedicated branch. Inspect the actual repository baseline; edit only `11-bim-data-pipeline/`. Do not change shared/root files, merge, or claim Revit/Power BI runtime validation. Follow the specified contracts and milestone commits; use synthetic fixtures if upstream projects are not ready. Run available pure/static tests and report exact commands, outputs, limitations and remaining Windows/Revit or BI acceptance steps. Preserve existing source files and use safe transaction/file policies. Provide a concise handoff for local validation. Do not embed private portfolio context or employer communications in repository files.
