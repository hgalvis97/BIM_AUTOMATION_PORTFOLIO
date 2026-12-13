# Project 05 — Revit Family Library Auditor

**Development Plan v4.0** | 2026-12-11 | **Status: PLANNED**
**Branch propuesta:** `feature/05-family-library-auditor`
**Entorno:** Revit 2024.3 (interfaz española), pyRevit 7.1, IronPython, Windows, VS Code, Git/GitHub.

> Este es un plan de implementación y aprendizaje, no un registro de funcionalidades ejecutadas. Las reglas, fixtures y nombres de carpeta son propuestas; validar el repositorio y los overloads de API al iniciar.

## 1. Business case and objective

Una biblioteca de RFA de distintas procedencias exige abrir cada archivo para revisar categorías, tipos y parámetros; los errores pueden propagarse al modelo.

**Goal:** Inventariar y auditar familias cargables en disco sin guardar cambios; generar datos reutilizables por 06, 10 y 11.

**User:** BIM Coordinator / VDC Specialist / BIM Content Manager (caso de uso ilustrativo). El valor se medirá con resultados reproducibles, no con promesas de ahorro.

## 2. MVP scope and exclusions

Elegir carpeta y reglas JSON; descubrir RFA sin recursividad inicialmente; abrir cada archivo en segundo plano, extraer categoría, tipos, parámetros, tipo de dato, binding y GUID cuando proceda; leer valores de tipo soportados; validar reglas por categoría; mostrar resumen pyRevit y exportar CSV/manifest. No evaluar valores de instancias colocadas a partir de defaults de familia. No guardar ni actualizar originales; si un archivo requiere upgrade, excluirlo del MVP.

**Advanced backlog (fuera de Definition of Done del MVP):** Escaneo recursivo, detección de duplicados por hash, familias cargadas mediante EditFamily, reglas por disciplina, UI WPF y comparación de versiones.

## 3. Test environment and prerequisites

Preparar 5–10 RFA locales de Revit 2024, preferentemente mobiliario o Generic Models al inicio. Crear variantes controladas: conforme, parámetro faltante, vacío, GUID incorrecto y un archivo inválido. Registrar manualmente tipos y parámetros esperados y hashes SHA-256 antes de ejecutar. No usar archivos de la empresa. Configurar una ruta de trabajo y otra de exportaciones; mantener RFA fuera de Git.

El primer paso local es verificar versión y ruta del entorno, crear copias de prueba y registrar baseline esperado. Los fixtures CSV/JSON se pueden versionar; los archivos Revit y datos privados no. No avanzar a escritura sobre modelos de producción.

## 4. Repository layout and architecture

Estructura propuesta; adaptar al árbol existente sin alterar otros proyectos. Los nombres de módulos pueden prefijarse para evitar colisiones entre extensiones.

```text
05-family-library-auditor/
  README.md
  src/FamilyAuditTools.extension/VDC.tab/Content Tools.panel/Revit Family Library Auditor.pushbutton/
    script.py
  src/FamilyAuditTools.extension/lib/                 # módulos con prefijo único, evitar colisiones
  config/                        # reglas de ejemplo y schema
  examples/                      # CSV/JSON sintéticos sanitizados
  tests/                         # pure tests + manual_test_plan.md
  screenshots/                   # evidencias verificadas
  sample-models/                 # RFA/RVT locales, no versionados
  outputs/                       # archivos locales, no versionados
```

`script.py` coordina; `discovery.py` enumera rutas y excluye backups; `family_reader.py` encapsula OpenDocumentFile, IsFamilyDocument, OwnerFamily y FamilyManager; `rules.py` valida DTOs (diccionarios sin objetos Revit); `reporting.py` exporta. Cerrar únicamente documentos abiertos por la herramienta con Close(False), en finally, registrando fallos de cierre. No abrir archivos ya abiertos por el usuario ni iniciar Transactions. Usar BasicFileInfo solo si se confirma que soporta la identificación requerida en RFA; si no, controlar el preflight con un método probado y el entorno de pruebas. FamilyType.AsString/AsDouble/AsInteger/AsElementId según almacenamiento; preservar estados missing, unset, unsupported, error. No serializar IDs de Revit como claves globales.

## 5. Input/output data contracts

Entradas: `config/family_standards.json` (schema_version, standard_id, standard_version, rules con rule_id, category_key, parameter_name, shared_guid opcional, binding, data_type, required_value). `category_key` independiente del idioma; si no se puede resolver una categoría, registrar REVIEW. Ejemplo sintético: Furniture exige un shared parameter de tipo `Portfolio_ContentCode` (Text, GUID fijo de muestra, valor no vacío). Salidas: `families.csv` (audit_run_id, library_id, file_id, content_hash, relative_path, internal_family_name, category_key, type_count, scan_status, error_code); `family_types.csv` (audit_run_id, file_id, type_key, type_name); `family_parameters.csv` (audit_run_id, file_id, parameter_key, name, shared_guid, binding, data_type, storage_type); `family_values.csv` (audit_run_id, file_id, type_key, parameter_key, value, unit, value_status); `findings.csv` (audit_run_id, file_id, target_key, rule_id, result, severity, expected, actual, message). `manifest.json` incluye esquema, estándar, hora UTC, conteos y archivos. file_id = clave determinista derivada de library_id y ruta relativa normalizada (única dentro de este portafolio); hash distingue revisiones, no identidad de negocio. type_key y parameter_key solo dentro del archivo y su revisión. Para parámetros compartidos, usar GUID; para no compartidos, identidad local documentada. CSV UTF-8 y formato decimal invariante.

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

### M01 — Family discovery and rules contract

- **Build:** Crear estructura, botón, selector de carpeta, enumerador determinista y carga/validación de JSON. Preparar fixture de reglas y pruebas puras para rutas, duplicados y esquema.
- **Test:** Ejecutar con carpeta vacía, 5 RFA y cancelación; ignorar extensiones ajenas y backups según política explícita.
- **Acceptance:** Lista y conteo coinciden con explorador; cancelación no abre nada; reglas inválidas impiden iniciar.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`05-m01-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p05): discover family files and validate rules`

### M02 — Family document lifecycle

- **Build:** Abrir una RFA local cerrada con Application.OpenDocumentFile; validar IsFamilyDocument; leer OwnerFamily y categoría; cerrar en finally sin guardar. Manejar archivo no soportado y documento ya abierto.
- **Test:** Inspeccionar una familia manualmente; ejecutar en archivo inválido y verificar documentos abiertos antes/después y hashes.
- **Acceptance:** Categoría correcta; no quedan documentos abiertos por la herramienta; originales intactos; error por archivo.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`05-m02-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p05): inspect family documents safely`

### M03 — Type and parameter inventory

- **Build:** Enumerar FamilyManager.Types y parámetros; mapear identidad, binding, GUID y valores por tipo soportados; separar definiciones de valores. Implementar normalización de texto y unidades solo para magnitudes conocidas.
- **Test:** Contrastar dos tipos, un shared y un no compartido; comprobar vacío, fórmula y datos no soportados.
- **Acceptance:** Inventario coincide con Family Types; no confunde instancia con tipo; sin GUID inventado ni valores silenciosamente descartados.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`05-m03-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p05): extract family types and parameter metadata`

### M04 — Standards validation

- **Build:** Evaluar reglas por categoría con resultados PASS/FAIL/REVIEW/NOT_APPLICABLE/ERROR; diferenciar ausencia, vacío, GUID/binding distinto y dato no evaluado.
- **Test:** Usar variantes de fixtures y matriz manual de resultados; regla no aplicable y regla inválida.
- **Acceptance:** Todos los hallazgos esperados aparecen una vez por target/regla; no se atribuye PASS a errores.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`05-m04-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p05): evaluate configurable family standards`

### M05 — Batch reporting and exports

- **Build:** Procesar lote secuencial, registrar tiempos y excepciones por archivo; exportar tablas/manifest y resumen pyRevit. No exportar rutas absolutas en evidencias públicas.
- **Test:** Lote mixto con un archivo inválido; revisar relaciones, UTF-8, delimitadores y reconciliación de totales.
- **Acceptance:** Cada archivo descubierto tiene resultado terminal; CSV se abre y concilia; errores no detienen el lote sin razón.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`05-m05-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p05): export audit results and batch summary`

### M06 — Revit acceptance and publication

- **Build:** Repetir suite en Revit 2024.3, revisar hashes, comparar manualmente y documentar límites; preparar fixture de salida sanitizado para 06/10/11.
- **Test:** Ejecutar todos los casos P05-Txx, capturar screenshots y benchmark equivalente.
- **Acceptance:** Pruebas críticas PASS, README en inglés, contratos y muestras documentados; handoff con SHA y pendientes.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`05-m06-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `docs(p05): publish verified family audit workflow`

## 7. Test matrix

| ID | Scenario | Expected outcome | Actual status |
|---|---|---|---|
| P05-T01 | Carpeta vacía/cancelación | Sin documentos abiertos ni error no controlado | NOT RUN |
| P05-T02 | Familia conforme con dos tipos | Inventario y PASS coinciden con inspección | NOT RUN |
| P05-T03 | Parámetro faltante y valor vacío | FAIL diferenciados por regla y tipo | NOT RUN |
| P05-T04 | Mismo nombre con GUID distinto o binding incorrecto | FAIL, sin coincidencia falsa | NOT RUN |
| P05-T05 | Tipo de dato no soportado o regla no aplicable | REVIEW o NOT_APPLICABLE, nunca PASS ficticio | NOT RUN |
| P05-T06 | Archivo corrupto/incompatible o ya abierto | Error/skip explícito; no cerrar documento del usuario | NOT RUN |
| P05-T07 | Lote mixto y cancelación entre archivos | Totales reconciliados, cierre y status terminal | NOT RUN |
| P05-T08 | Hash antes/después y CSV con acentos/comas | Originales intactos, datos legibles y relaciones válidas | NOT RUN |

Para cada prueba registrar: fecha, entorno, SHA, fixture y versión de esquema, pasos, expected, actual, PASS/FAIL/NOT RUN, evidencia y issue asociado. Para fallos inducidos, documentar mecanismo de prueba que no llegue a código de producción. Para writes comprobar originales y copias independientemente; no confundir rollback transaccional con recuperar archivos guardados.

## 8. Metrics and portfolio evidence

Archivos descubiertos/procesados/error; cobertura de reglas; hallazgos confirmados; tiempo de preparación, ejecución y revisión; comparación manual/automatizada sobre los mismos RFA.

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

06 consume reglas y hallazgos; 10 consume inventario y hash; 11 consume manifest y tablas. Congelar fixtures y esquema v1 tras pruebas; no exigir importar el código de 05 para que otra rama funcione.

**Transfer template:** project/status; branch & SHA; actual paths; installed environment; implemented features; tests executed + evidence; limitations; API lessons; exported schemas + fixture location; next-project dependencies; decisions pending. Registrar feedback de Roberto solo en el contexto privado, no en GitHub público.

## 11. Technical references and learning agenda

- https://help.autodesk.com/cloudhelp/2024/ESP/Revit-API/files/Revit_API_Developers_Guide/Revit_Geometric_Elements/Family_Documents/Revit_API_Revit_API_Developers_Guide_Revit_Geometric_Elements_Family_Documents_About_family_documents_html.html
- https://www.revitapidocs.com/2024/
- https://docs.pyrevitlabs.io/ (cuando aplique)

Consultar documentación de la versión 2024 y confirmar firmas en Revit local; las referencias no garantizan compatibilidad de todos los overloads. Después de cada milestone, explicar el flujo, revisar clases utilizadas, justificar decisiones de seguridad y anotar una lección que puedas explicar en entrevista.

## 12. Starter prompts

### ChatGPT — dedicated project

> Iniciemos **Project 05 — Revit Family Library Auditor**. Usa este plan, el roadmap maestro v4 y el contexto histórico del portafolio. Los proyectos 01–04 ya fueron desarrollados según mi actualización. Revisa el repo y la carpeta propuesta antes de afirmar su estado. Entorno: Revit 2024.3 (interfaz española), pyRevit 7.1, IronPython, Windows, VS Code, Git/GitHub. Empieza por M01; diferencia código implementado de pruebas reales. Explica en español; código, comentarios, UI y README en inglés. Trabaja con bloques completos y milestones comprobables. No modifiques otros proyectos ni publiques cambios sin mi autorización. Al finalizar, prepara el handoff y el checkpoint que corresponda.

### Codex Cloud — implementation task

> Implement Project 05 — Revit Family Library Auditor from this plan on its dedicated branch. Inspect the actual repository baseline; edit only `05-family-library-auditor/`. Do not change shared/root files, merge, or claim Revit/Power BI runtime validation. Follow the specified contracts and milestone commits; use synthetic fixtures if upstream projects are not ready. Run available pure/static tests and report exact commands, outputs, limitations and remaining Windows/Revit or BI acceptance steps. Preserve existing source files and use safe transaction/file policies. Provide a concise handoff for local validation. Do not embed private portfolio context or employer communications in repository files.
