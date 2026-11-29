# Project 04 — BIM Smart QA Auditor

**Master development guide and agent execution contract**  
**Version:** 1.0 — Approved concept / proposed technical defaults  
**Date:** 2026-11-29  
**Status:** PLANNED — No Project 04 implementation or Revit test is evidenced by this guide.  
**Repository:** https://github.com/hgalvis97/BIM_AUTOMATION_PORTFOLIO  
**Development branch:** `feature/smart-qa-auditor`  
**Project folder:** `04-bim-smart-qa/`

> **Instrucción principal para el agente:** Este documento define el alcance, los contratos técnicos y los criterios de aceptación. Trabaja en una sola fase a la vez. Entrega código comprobable, instrucciones de prueba y documentación; detente antes de la siguiente fase hasta recibir aprobación explícita del usuario. Nunca declares una prueba de Revit como exitosa si no existe evidencia real. No modifiques los proyectos 01, 02 o 03.

## 0. Cómo utilizar este documento

Este archivo está pensado para ser entregado directamente a un agente de desarrollo que tenga acceso al repositorio local (por ejemplo, Codex o Claude Code). Es simultáneamente una especificación de producto, un plan de implementación y una guía de validación humana. El usuario ejecutará el botón en Revit, comprobará los resultados y aportará capturas de pantalla; el agente podrá mantener el código, los registros y la documentación.

**Orden de autoridad:** instrucciones explícitas actuales del usuario → esta guía para Project 04 → documento compartido `BIM_AUTOMATION_PROJECT_CONTEXT.md` (en la fuente disponible figura como `BIM_AUTOMATION_PROJECT_CONTEXT_UPDATED.md`, versión 2.0, 2026-11-24) → código real del repositorio → documentación de las APIs. Si existe una contradicción material, documentarla y no cambiar silenciosamente un requisito. El repositorio determina qué código existe; las ejecuciones reales de Revit determinan qué funciona.

**Idiomas:** explicaciones, comunicación con el usuario y esta guía en español; código, comentarios, labels de interfaz, mensajes de error del producto, README, CHANGELOG, test IDs y commits en inglés.

### Estado inicial y puertas de aprobación

| Gate | Entregable | Estado inicial | Aprobación humana |
|---|---|---|---|
| M00 | Preflight y entorno | NOT STARTED | Pendiente |
| M01 | Model Discovery | NOT STARTED | Pendiente |
| M02 | QA Rule Engine | NOT STARTED | Pendiente |
| M03 | Report & CSV Export | NOT STARTED | Pendiente |
| M04 | Safety & Edge Cases | NOT STARTED | Pendiente |
| M05 | Configurable Rules | NOT STARTED | Pendiente |
| M06 | Portfolio Release | NOT STARTED | Pendiente |

El MVP funcional termina en M03. M04 y M05 consolidan robustez y flexibilidad; M06 prepara la publicación. Las protecciones básicas no se posponen hasta M04: son obligatorias desde la primera fase que las necesite. M00 es un preflight adicional para que el agente no trabaje sobre supuestos incorrectos.

## 1. Product vision

**Nombre del producto:** BIM Smart QA Auditor. **Botón:** `Smart QA`. **Tagline:** `Configurable model quality checks for Autodesk Revit`.

Construir una extensión pyRevit que permita descubrir categorías existentes en un documento activo, seleccionar categorías auditables, aplicar reglas BIM específicas y generar hallazgos trazables, navegables y exportables a CSV. El auditor evalúa requisitos declarados; no certifica la calidad general del modelo ni cumplimiento normativo.

### User story

> As a BIM coordinator, I want to discover the model categories, select which ones to audit, run relevant quality checks, navigate to affected elements, and export the findings to CSV, so that I can review model information quality without modifying the Revit model.

### Relación con los otros proyectos

| Project | Responsabilidad | Reutilización permitida en Project 04 |
|---|---|---|
| 01 — BIM Model QA Checker | Auditoría read-only de puertas | Ideas de extracción, normalización, validaciones y enlaces. Consultar y adaptar el código local sin modificarlo. |
| 02 — Batch Parameter Editor | Edición controlada de parámetros | Selección, validación de entradas y reporte. No reutilizar operaciones de escritura. |
| 03 — BIM Quantity Extractor | Extracción y agrupación de cantidades | Esquemas y exportación de datos como referencia, si existen. No depender de su implementación. |
| 04 — BIM Smart QA Auditor | Auditoría multi-categoría basada en reglas | Extensión y módulos independientes. |

Contexto histórico: Project 01 reportó 16 puertas y 5 tipos utilizados en el modelo de muestra, y verificó Missing Mark y Duplicate Mark (Mark `206A`). Esos resultados no son evidencia de Project 04. Las reglas de dimensiones del Project 01 no tuvieron cobertura controlada completa. Project 02 tuvo pruebas parciales. No asumir que Project 03 está terminado: revisar el repositorio actual si importa.

## 2. Entorno y restricciones

| Componente | Requisito |
|---|---|
| OS | Windows |
| Revit | Autodesk Revit 2024.3, interfaz en español |
| pyRevit | 7.1 (build histórico 7.1.0.26319; verificar instalado) |
| Runtime | IronPython; confirmar versión efectiva, usar inicialmente sintaxis compatible con Python 2.7 |
| Editor | VS Code / agente con acceso al workspace |
| Version control | Git / GitHub, rama aislada |
| Model | Copia local de `racbasicsampleproject.rvt` |
| Network | No requerida para ejecutar el auditor |

No instalar paquetes de Python ni cambiar el motor de pyRevit como solución automática. Evitar f-strings, dataclasses, type hints de Python 3 y APIs exclusivas de CPython mientras el motor sea IronPython 2.7. Usar biblioteca estándar compatible, `Autodesk.Revit.DB`, utilidades pyRevit y .NET cuando proceda. Revisar firmas contra la versión instalada y no copiar APIs de Revit 2025/2026 sin verificación. La API de Revit debe usarse dentro del contexto válido del comando, en su hilo; no lanzar consultas Revit desde background threads.

## 3. Scope y prioridades

### Requisitos del MVP (M01–M03)

| ID | Requisito | Prioridad |
|---|---|---|
| FR-01 | Validar documento activo, de proyecto y anfitrión | MUST |
| FR-02 | Descubrir categorías de modelo presentes y contar instancias | MUST |
| FR-03 | Mostrar inventario distinguido por soporte de auditoría | MUST |
| FR-04 | Seleccionar una o varias categorías auditables | MUST |
| FR-05 | Ejecutar reglas predefinidas para Doors y Windows | MUST |
| FR-06 | Registrar resultados por elemento y regla, con severidad y explicación | MUST |
| FR-07 | Reporte pyRevit con resumen, cobertura, hallazgos y enlaces | MUST |
| FR-08 | Exportar hallazgos a CSV mediante diálogo de guardado | MUST |
| NFR-01 | No modificar el modelo, no usar transacciones | MUST |
| NFR-02 | Manejar cancelaciones, datos faltantes y fallos parciales | MUST |
| NFR-03 | Identificadores estables, formatos independientes del idioma | MUST |
| NFR-04 | No requerir nube ni librerías externas | MUST |

M04 endurece NFR-01/02/03 y verifica escalabilidad razonable. M05 implementa selección de reglas y perfiles/configuración limitada; la arquitectura permite extender categorías, pero una categoría nueva requiere sus propias reglas y pruebas. M06 publica una versión reproducible.

### Fuera de alcance inicial

- Modificar, corregir automáticamente, borrar o crear elementos, parámetros, vistas o schedules; tampoco guardar/sincronizar el modelo.
- Modelos vinculados, auditoría federada, documentos de familia, exportación IFC/BCF, ejecución IDS, clashes geométricos o evaluación de códigos de construcción.
- Scope por vista, selección individual, nivel o disciplina: mejoras posteriores. La selección del MVP es de **categorías**, no de elementos individuales.
- WPF personalizada, dashboard Power BI, reglas arbitrarias mediante código proporcionado por usuario, IA/LLM en la ejecución, web services.
- Auditoría de Walls, Floors, Rooms, Furniture y MEP en el MVP. Pueden aparecer en el inventario como `Not supported`; no se confunde visibilidad con cobertura.

## 4. Functional workflow and UX

### 4.1 Secuencia de ejecución

```text
Click Smart QA
    -> Validate active project document
    -> Discover host model categories and instance counts
    -> Show inventory (supported / not supported)
    -> Select supported categories (multi-select)
    -> Select rules/profile (M05; defaults before M05)
    -> Confirm scope and duplicate-mark policy
    -> Extract element records and evaluate applicable rules
    -> Show audit report and clickable findings
    -> Offer Export CSV / Close
    -> Save CSV only to a user-selected destination
```

Usar inicialmente `forms.SelectFromList.show(multiselect=True)`, `forms.alert`, `forms.save_file`, `script.get_output()`, `output.linkify()` y `forms.ProgressBar` si son compatibles con el runtime instalado. Para el inventario puede emplearse una tabla en output y un diálogo separado de selección; no hacer seleccionables categorías sin reglas. Todos los labels del producto en inglés. Los nombres procedentes del modelo pueden seguir en español, Unicode u otros idiomas.

### 4.2 Estados visibles

- `No active project document.` / `Family documents are not supported.`: salida segura.
- `No supported categories found.`: mostrar inventario si existe; no declarar una auditoría exitosa.
- `Select categories to audit`: lista ordenada con cantidades; conservar un ID interno distinto del label.
- `Audit Scope`: host document, selected categories, rule set, expected counts, duplicates within each selected category across the host model.
- `Audit Completed`, `Audit Incomplete`, `Audit Cancelled`, `Audit Failed`: estados distintos, con motivos. No mezclar cancelación con fallo.
- `Export Findings (CSV)` o `Close`. Si el guardado se cancela, preservar el reporte visual.

### 4.3 Inventario conceptual (no son datos reales)

```text
MODEL CATEGORY INVENTORY
Category              Instances      Audit Support
Doors                        16      Supported
Windows                      24      Supported
Walls                       132      Not supported
Rooms                        32      Not supported

Select categories to audit
[x] Doors (16)
[x] Windows (24)
[Run Audit] [Cancel]
```

La UI puede traducir al inglés los nombres de las categorías soportadas a partir de su ID, sin utilizar el label para tomar decisiones. Para categorías no soportadas se admite el nombre localizado de Revit como dato del modelo. No inventar números ni mostrar cero como si hubiera una categoría presente cuando no se encontró ninguna instancia.

## 5. Arquitectura de código

### 5.1 Estructura objetivo

```text
04-bim-smart-qa/
  src/
    SmartQATools.extension/
      VDC.tab/
        Quality Control.panel/
          Smart QA.pushbutton/
            script.py
            bundle.yaml             # optional, verify local conventions
            icon.png                # optional until release
      lib/
        smartqa/
          __init__.py
          model_scanner.py
          element_extractor.py
          rule_engine.py
          qa_rules.py
          report_builder.py
          csv_exporter.py
          config.py                # M05
          profiles/                # M05, if external profiles are used
  tests/
    test_rules.py
    test_csv_export.py
    fixtures/
  docs/
    MASTER_GUIDE.md                # copy of this guide
    TEST_PLAN.md
    VALIDATION_LOG.md
    DECISIONS.md
  screenshots/
  sample-models/                   # local, ignored by Git
  README.md
  CHANGELOG.md
```

Ubicar `lib/smartqa/` dentro de la extensión para seguir las convenciones de pyRevit y evitar nombres globales de módulo genéricos. Verificar que `import smartqa...` funcione efectivamente en el botón de la instalación 7.1. El directorio `src/` será el candidato para registro en pyRevit, no la raíz completa del repositorio; comprobarlo según configuración actual y no desregistrar las otras extensiones. Usar rutas relativas derivadas del script/módulo, no del current working directory. Crear archivos conforme a cada fase, sin esqueletos vacíos innecesarios.

### 5.2 Contratos y responsabilidades

| Module | Suggested interface | Responsibility |
|---|---|---|
| script.py | `main()` | Obtener doc/uidoc, coordinar UI, ejecución y guardado; un único entrypoint. |
| model_scanner.py | `scan_model(doc)`, `collect_category(doc, category_key)` | Inventario, filtros, conteos y alcance. |
| element_extractor.py | `extract_element(doc, element, type_cache)` | Datos simples y estados de lectura; resolver tipo y parámetros. |
| qa_rules.py | `get_rules()`, rule evaluators | Registro de reglas y condiciones declaradas; reglas puras cuando sea posible. |
| rule_engine.py | `run_audit(records, rules, context)` | Aplicabilidad, índice de duplicados, evaluación aislada, contadores y resultados. |
| report_builder.py | `render_report(output, result)` | Resumen, tablas, enlaces seguros, límites visuales. |
| csv_exporter.py | `export_findings(path, result)` | Serialización, protección de celdas, codificación y errores de I/O. |
| config.py | `load_profile()`, `validate_profile()` | Validar configuración, activar reglas permitidas; sin evaluación de código externo. |

Los nombres son contratos propuestos, no interfaces implementadas. Se permiten refactors internos coherentes con estos límites. Documentar cambios relevantes en `DECISIONS.md`.

### 5.3 Revit API y estrategia de descubrimiento

1. `FilteredElementCollector(doc).WhereElementIsNotElementType()` como punto de partida; limitar a categorías de modelo (`CategoryType.Model`), categoría válida y elementos que no sean view-specific. Excluir explícitamente contenedores de links/imports, definiciones de tipo y objetos fuera del alcance, incluidos elementos internos conocidos; la lista concreta debe verificarse con el modelo real. No incluir elementos de documentos vinculados. No exigir geometría, porque Rooms y otros objetos informativos pueden carecer de ella.
2. Inventariar las instancias por `Category.Id`, no por texto ni por familias cargadas. Mantener los IDs de `BuiltInCategory.OST_Doors` y `OST_Windows` como clave de soporte. No enumerar solo `doc.Settings.Categories`: indica categorías disponibles, no instancias existentes.
3. El conteo de descubrimiento representa instancias accesibles que cumplen el filtro de inventario, no todos los objetos internos de Revit. Incluir en el alcance de host las instancias de grupos si son legibles: la auditoría no las modifica. No ocultar automáticamente elementos de opciones de diseño o fases; declarar que el MVP no filtra por esas dimensiones.
4. Recolectar únicamente categorías seleccionadas para extracción detallada mediante filtros nativos. No repetir el escaneo por cada regla. Usar caché por ID de tipo dentro de la ejecución. Comprobar que el conjunto auditado concuerda con el inventario o advertir discrepancias.
5. `GetTypeId()` + `Document.GetElement()` para resolución de tipos. `ElementId.InvalidElementId` o tipo no resoluble son casos diferentes a ausencia de parámetros del tipo. Preferir `ElementId.Value` en Revit 2024 para preservar 64 bits; comprobar compatibilidad de acceso y `output.linkify()` con IDs reales, no truncarlos con conversiones a Int32.
6. `Element.UniqueId` para trazabilidad dentro del documento, junto con `ElementId` y contexto de modelo; no asumir unicidad universal entre copias de documentos. No persistir objetos API vivos en CSV ni entre ejecuciones.
7. `Parameter`, `StorageType`, `HasValue`, `AsString()`, `AsDouble()`, `get_Parameter(BuiltInParameter)` y `UnitUtils.ConvertFromInternalUnits(..., UnitTypeId.Millimeters)` para valores de longitud. Verificar las identidades de parámetros de puertas/ventanas en Revit 2024 y familias reales. El nombre de presentación no es la identidad.
8. Evitar `LookupParameter()` por defecto: idioma y nombres duplicados pueden producir lecturas incorrectas. Para parámetros compartidos futuros, preferir GUID; para parámetros de proyecto, ID document-scoped y validación. No elegir arbitrariamente entre coincidencias.

### 5.4 Lectura y contratos de datos

Representar datos con diccionarios/listas y valores simples compatibles con IronPython. Un `ElementRecord` mínimo contiene `category_key`, `category_name`, `element_id`, `unique_id`, `family`, `type_name`, `type_id`, `type_state`, `parameters` y `extraction_errors`. `family`/`type_name` pueden no estar disponibles; no inventarlos ni abortar el resto. Registrar origen `INSTANCE` o `TYPE` en cada lectura.

Cada lectura de parámetro devuelve un estado y valor, no un valor por defecto ambiguo:

| Read state | Meaning |
|---|---|
| VALUE | Valor obtenido con storage/spec esperado |
| EMPTY | Parámetro presente pero sin valor significativo |
| MISSING | Parámetro no encontrado |
| WRONG_STORAGE | StorageType inesperado |
| WRONG_SPEC | Magnitud incompatible con la regla |
| READ_ERROR | Excepción o lectura no completada |

Para Mark, usar el parámetro de instancia de identidad integrada (candidato `ALL_MODEL_MARK`, verificar). Para Width/Height, seguir la idea del Project 01: consultar el parámetro de longitud del tipo y recurrir a instancia si no existe un valor de tipo utilizable por ausencia o vacío; no sustituir un valor real cero/negativo por un fallback para ocultar un incumplimiento. Si hay conflicto de storage/spec o error de lectura, conservar el motivo; no enmascararlo. No convertir un valor no disponible a 0. No comparar valores de longitud antes de conocer su magnitud y unidades. Verificar valores finitos.

## 6. Rule engine specification

### 6.1 Registry and applicability

Cada regla debe declarar `rule_id`, `name`, `supported_categories`, `parameter_key` (si aplica), `default_severity`, `expected_condition`, `enabled_by_default`, `scope` y evaluador. ID inmutable dentro de la versión de contrato. Registrar `rule_set_version` y configuración aplicada en el resultado. No ejecutar reglas de Doors en otras categorías sin compatibilidad explícita.

### 6.2 Initial rules (M02)

| Rule ID | Categories | Rule / expected condition | Non-pass behavior |
|---|---|---|---|
| ID-001 | Doors, Windows | Instance Mark contains non-whitespace text | EMPTY → FAIL/ERROR; unavailable or unreadable → NOT_EVALUATED/REVIEW |
| ID-002 | Doors, Windows | Normalized non-empty Mark is unique within its category in the host model | Duplicate → FAIL/WARNING; unreadable → NOT_EVALUATED/REVIEW |
| ID-003 | Doors, Windows | Instance has a valid and resolvable type | Invalid or unresolved ID → FAIL/ERROR; lookup exception → NOT_EVALUATED/REVIEW |
| DIM-001 | Doors, Windows | Width available as a valid length | Missing, empty or unreadable → NOT_EVALUATED/REVIEW |
| DIM-002 | Doors, Windows | Width > 0 mm | Non-positive value → FAIL/ERROR; unavailable → SKIPPED (DIM-001 reports it) |
| DIM-003 | Doors, Windows | Height available as a valid length | Missing, empty or unreadable → NOT_EVALUATED/REVIEW |
| DIM-004 | Doors, Windows | Height > 0 mm | Non-positive value → FAIL/ERROR; unavailable → SKIPPED (DIM-003 reports it) |

Las reglas sobre Width y Height verifican datos de parámetros, no la geometría efectiva. Un tamaño positivo no prueba que sea adecuado para una norma. La identificación de tipos faltantes se limita a categorías donde se espera que exista un tipo. La severidad de Missing Mark y Duplicate Mark es una política del perfil inicial, no un estándar universal. `Missing Level`, Rooms, Fire Rating y otras reglas no están en M02; se pueden proponer posteriormente.

### 6.3 Duplicate Mark policy

- Comparar cadenas Unicode normalizadas de forma determinista mediante trim y comparación sin distinción de mayúsculas (método compatible con runtime; probar Unicode). Conservar el original en el resultado. No eliminar espacios interiores, ceros iniciales ni puntuación.
- Excluir valores vacíos de la agrupación: pertenecen a ID-001; el chequeo de duplicidad queda SKIPPED para esos valores.
- El dominio por defecto es **misma categoría, todo el host**, incluyendo las instancias de las categorías seleccionadas que cumplen el alcance declarado. Doors y Windows no se comparan entre sí. No limitar por familia, tipo, nivel, vista, fase u opción de diseño en el MVP.
- Emitir un hallazgo por instancia afectada (dos elementos duplicados generan dos hallazgos ID-002); registrar la cantidad de coincidencias y los IDs relacionados si están disponibles.
- Construir un índice de Marks una vez por categoría; evitar comparaciones O(n²). Si faltan lecturas de Mark, una duplicidad observada sigue siendo comprobable, pero no confirmar unicidad de valores aparentemente únicos en un índice incompleto: marcar esas evaluaciones NOT_EVALUATED/REVIEW, explicar cobertura incompleta.

### 6.4 Status vs severity (no son equivalentes)

| Evaluation status | Severity | Hallazgo exportado |
|---|---|---|
| PASS | None | No |
| FAIL | ERROR or WARNING | Sí |
| NOT_EVALUATED | REVIEW | Sí, con explicación técnica |
| SKIPPED | None | No; sí se contabiliza en resumen |

Regla desactivada o no aplicable no entra en el denominador de evaluaciones elegibles. Un SKIPPED de regla dependiente sí se registra si el par elemento-regla fue planificado. `REVIEW` expresa incertidumbre, no un incumplimiento confirmado. Separar los errores de ejecución del negocio: una excepción no equivale a un fallo BIM. Aislar excepciones por regla/elemento cuando sea seguro; registrar el problema y conservar el resto. No silenciar excepciones globales.

### 6.5 Result model and coverage

`AuditResult` contiene: `audit_id` (UUID), `audit_timestamp_utc` (ISO 8601), `model_name`, `scope`, `rule_set_version`, `selected_categories`, `enabled_rule_ids`, `audit_status`, `inventory`, `evaluations`, `findings`, `technical_issues` y métricas.

Estados de ejecución: `COMPLETED` (se recorrieron las evaluaciones planificadas, aunque existan REVIEW), `INCOMPLETE` (no se pudo procesar todo el alcance), `CANCELLED`, `FAILED`. Distinguir el estado de ejecución de la cobertura: una corrida completada puede tener reglas NOT_EVALUATED. La UI debe señalar cobertura parcial o indeterminada. Si se cancela una auditoría durante ejecución, descartar exportación normal y mostrar el mensaje de cancelación; una exportación parcial de una corrida incompleta requiere confirmación explícita y conserva su estado en el CSV.

Contadores: elementos en scope, extraídos, no procesados, elementos con al menos un hallazgo, hallazgos por severidad y regla, evaluaciones planificadas/ejecutadas/PASS/FAIL/NOT_EVALUATED/SKIPPED, problemas técnicos. Contabilizar pares elemento-regla una sola vez; los pendientes sin intento se muestran aparte. Verificar reconciliación de totales. No mostrar `100% compliant` ni inventar un health score. `No findings for evaluated rules` solo cuando corresponda, junto con cobertura y límites.

## 7. Report and export contract (M03)

### 7.1 Report layout

1. **Audit information:** document name (not full path), audit ID, UTC time, scope, rule set/profile, execution status and coverage note.
2. **Model inventory:** category, discovered count, supported status, selected status.
3. **Summary:** scoped and processed elements, distinct affected elements, total findings by severity, planned and evaluated checks, skipped and not evaluated checks, technical issues.
4. **Results by category and rule:** counts with explicit denominators and active policies.
5. **Findings table:** clickable Element ID where supported, category, family/type, rule, parameter, observed value, expected condition, severity and description. Group by category and then severity/rule; stable sorting by IDs.
6. **Limitations and next action:** explain unprocessed scope, unavailable data, exclusions, and offer export.

Use `output.linkify()` with the native ID while the source document is valid. Clicking a link may change selection/zoom, not model data. A link may fail if an element is no longer available or the active document changes; fall back to plain text and do not treat navigation failure as a model defect. Escape all model-sourced content inserted into HTML, including Mark, family/type and document names; only trusted generated markup such as links may bypass escaping. Never render arbitrary model text as executable HTML or JavaScript.

For large reports, cap displayed findings initially at 500 (configurable implementation constant) and clearly say `Showing first 500 of N findings`. Summary and CSV cover all collected findings, not just the visible rows. Do not apply silent data truncation.

### 7.2 CSV schema v1

One row per finding (FAIL or NOT_EVALUATED). A type-level defect may affect several instances; each row refers to one audited instance and can include its type ID. Report counts distinguish findings, affected instances and types. No fake summary row in the findings file.

| Column | Contract |
|---|---|
| AuditId | UUID of run |
| AuditTimestampUtc | ISO 8601 UTC |
| AuditStatus | COMPLETED / INCOMPLETE |
| SchemaVersion | `1.0` |
| RuleSetVersion | Version of the rule definitions |
| ProfileName | Active profile label or `Default` |
| ModelName | Document title, no absolute path |
| Scope | `HOST_SELECTED_CATEGORIES` |
| Category | Stable English label for supported categories |
| CategoryId | Category ID as decimal text |
| ElementId | Decimal ID, preserve 64 bits |
| UniqueId | Revit persistent element identifier |
| Family | Family name, empty if unavailable |
| Type | Type name, empty if unavailable |
| TypeId | Decimal ID, empty if unavailable |
| RuleId | Stable rule ID |
| Parameter | Logical parameter name, empty for non-parameter checks |
| ParameterSource | INSTANCE / TYPE / empty |
| ReadState | State of the associated parameter read, empty when not applicable |
| CurrentValue | Original observed value (numeric value serialized invariantly where applicable) |
| Unit | `mm` for dimensions; otherwise empty |
| ExpectedCondition | Human-readable expectation |
| Issue | Short issue label |
| Severity | ERROR / WARNING / REVIEW |
| Status | FAIL / NOT_EVALUATED |
| Description | Detailed explanation |
| RelatedElementIds | Optional semicolon-separated decimal IDs |

CSV header ordering is fixed for v1. UTF-8 with BOM for common Windows Excel workflows, comma delimiter, CRLF row endings, proper CSV quoting, invariant decimal point, no thousands separators. Preserve Unicode, quotes, commas and line breaks. Use a verified IronPython-compatible writer or .NET writer with correct escaping; do not assume the Python 2 `csv` module handles Unicode transparently. Avoid importing pandas. For long IDs and Marks with leading zeros, instruct users to import identifier columns as Text via Excel Power Query or Data > From Text/CSV; quoting alone is not a guarantee against Excel coercion.

**CSV injection defense:** for untrusted text fields, neutralize spreadsheet formula triggers such as `=`, `+`, `-`, `@`, leading tab/CR/LF and leading whitespace preceding dangerous prefixes; document the chosen text-prefix escaping behavior and test it. Preserve typed, internally generated numerical values (e.g. negative length) as numeric data, not as untrusted arbitrary strings. HTML report preserves original data in escaped form; CSV may carry protective apostrophes on text fields. Quoting CSV alone is not formula-injection protection. Do not generate Excel formula wrappers for IDs.

**File behavior:** default filename `BIM_QA_Findings_YYYYMMDD_HHMMSS.csv` (UTC, optionally append audit ID suffix). Ask user for a destination using a save dialog. No automatic overwrite; require explicit confirmation if the path already exists. Prefer writing to a temporary file in the same directory and replacing/moving only once writing is successful using APIs compatible with Windows/IronPython; do not delete the previous file before replacement succeeds. Clean up temporary files on handled failure. Show `Export successful` only after successful write and close. On access denied, locked file or invalid path, retain the report and offer a new destination or cancel. Do not send data over the network.

A run with no findings may export a header-only CSV. Clearly explain that a findings CSV alone does not establish the scope or coverage of a clean audit. For the MVP the run summary remains in pyRevit; optional separate audit-summary CSV/JSON is a later enhancement, useful for Power BI trends. An incomplete run may be exported only with explicit confirmation; every row carries `INCOMPLETE`. Do not offer an empty incomplete findings export as proof of results.

## 8. Safety, reliability and performance

| ID | Control | Required behavior |
|---|---|---|
| S-01 | Model read-only | No Transaction, SubTransaction, TransactionGroup, Parameter.Set, Document.Delete, creation, Save, SaveAs, or synchronization. No hidden write through helpers or external commands. |
| S-02 | Context validation | Reject missing/invalid doc or family doc. Host only. No requirement that the model be writable; read-only documents can be audited if accessible. |
| S-03 | User cancellation | Cancel selections or save without modifying model or producing misleading results. In loops, check cancellation at bounded intervals. |
| S-04 | Data integrity | Distinguish missing, empty, wrong storage/spec, errors, zero and valid values. |
| S-05 | Language independence | Use stable IDs for built-ins and category identity; do not rely on Spanish/English labels. |
| S-06 | Partial execution | Record failed reads and exceptions, mark incomplete scope correctly; never hide missing evaluations as PASS. |
| S-07 | Output safety | Escape HTML and defend CSV cells; avoid leaking private file paths or unnecessary parameters. |
| S-08 | Efficiency | Single discovery pass, category-filtered extraction, type cache, indexed duplicates, bounded output and progress/cancel. |
| S-09 | Privacy | Local execution only; no credentials, telemetry, real client RVTs or raw sensitive exports in Git. |
| S-10 | Test isolation | User creates controlled defects only in local test-model copies; agent never modifies a real model. |

Because the auditor does not write to the model, a transaction or rollback is unnecessary and must not be introduced. Document that the user may manually change a separate test copy to create scenarios; those changes are not actions of the auditor. For read-only verification, compare selected element values and saved baseline before/after the run and check document modified-state if exposed by the runtime; do not rely solely on one indicator. Compare only equivalent states (the model may already be modified before execution). No automated saving for comparison.

Performance goal: collect elapsed time and scoped count per run; start with the Autodesk sample, later optionally use a larger authorized local model. Avoid an arbitrary universal time SLA before measurement. Record bottlenecks, and ensure no silent omission or truncation in exchange for speed. Handle cancellation using supported synchronous pyRevit UI; do not move API calls to worker threads. Test cancellation during a long operation in M04 or document why no reproducible long case was available.

## 9. Agent operating protocol

### 9.1 Authorization boundaries

The user authorizes implementation of Project 04 by phase, not unrestricted changes. Before editing, the agent inspects `git status --short`, current branch, existing directory tree, Project 01 source, `.gitignore` and project/root README. Inspect remote configuration if accessible; do not assume local paths, branch freshness or clean state. Do not discard/stash existing user changes automatically. Do not modify other project folders, change the installed runtime, install dependencies, alter unrelated extension configuration, overwrite models, or use destructive Git operations. If there is a genuine blocking conflict, report it with options.

- Work on `feature/smart-qa-auditor`; create it from a verified suitable base only with user authorization. Do not force-push, reset --hard or rebase shared history. Never stage unrelated changes.
- Keep code changes limited to the current phase and Project 04; root `.gitignore` and portfolio README updates require a justified minimal change and explicit review. Project 01 stays intact.
- The agent may run non-destructive static checks, compatibility checks and pure unit tests. It must not simulate Revit results and represent them as real execution. If the agent cannot operate Revit, state it and provide manual instructions. Do not use Revit automation or UI-control workarounds without user authorization.
- Request approval before moving to the next milestone, creating/pushing a milestone commit or merging to main. If the user grants a specific Git action, execute only that action and verify result. No publication of files or screenshots without checking for sensitive content.

### 9.2 Build → Test → Commit → Document → Learn, for every gate

1. **Build:** explain phase objective; inspect relevant files; implement a small, complete change; show file paths and summary/diff. If providing code in chat, give complete files, not fragmentary edits.
2. **Test:** run available automated checks; list exact command, environment and actual result. Give manual Revit procedure with baseline, controlled inputs, expected output and screenshot names. User executes and sends evidence. If tests fail, fix within current gate and repeat. No progression on a mandatory failed or unverified acceptance criterion without a documented explicit scope waiver.
3. **Commit:** after user confirms the gate tests and authorizes the commit, stage only phase files, review diff and commit using the suggested message or an accurate equivalent. Capture commit hash. Push only if approved.
4. **Document:** update README, `docs/VALIDATION_LOG.md`, `docs/DECISIONS.md` when needed, and CHANGELOG. Documentation and screenshots may be included in the milestone commit if already ready, or a separate documentation commit after approval. Use screenshot evidence supplied by the user, not invented files or image placeholders presented as evidence.
5. **Learn:** briefly explain core Revit API concepts and design choices implemented, distinguishing verified functionality and limitations. Ask user to approve next gate. Do not start it on your own.

A gate is `APPROVED` only when the acceptance conditions have been satisfied or explicitly waived with reason and the user has approved it. A blocked or waived test is never relabeled PASS. If the agent has no Git/Revit access, deliver commands/instructions and request actual results; no claim of commit or successful test without evidence.

## 10. Milestone implementation and acceptance plan

### M00 — Repository & environment preflight

**Goal:** Establish the actual workspace before changing source code.

**Tasks:** inspect local repo, branch and current changes; confirm Revit 2024.3 and installed pyRevit version/engine; locate Project 01 script and review its tested patterns; confirm extension loading conventions; confirm local sample model and create/ask user to create a separate test copy `04-bim-smart-qa/sample-models/smart-qa-test.rvt`; verify `.gitignore` excludes RVTs, backups, caches and sensitive output. Agree branch creation and ensure only Project 04 changes. Create the documentation skeleton and optionally place this guide at `docs/MASTER_GUIDE.md`.

| Test | Acceptance criterion |
|---|---|
| PRE-01 | Current branch and working tree recorded; unrelated changes preserved. |
| PRE-02 | Actual Revit/pyRevit/runtime version confirmed by user or reliable local evidence. |
| PRE-03 | Dedicated test-model copy identified; ignore check confirms RVT is not tracked. |
| PRE-04 | Extension registration strategy verified, prior tools remain registered. |

**Evidence:** `00-environment-versions.png` (if needed); terminal output for Git and ignore verification; actual workspace path in local log only if safe. **Suggested commit:** `docs(qa): establish project scope and validation plan` (if documentation is created). **Gate:** user confirms prerequisites, branch and sample model before M01.

### M01 — Model Discovery

**Goal:** Working `Smart QA` button that inventories categories and enables multi-select; no claim of rule evaluation yet.

**Deliverables:** extension/bundle, module import smoke test, document validation, category discovery, inventory table, list of supported categories with counts, selection and cancellation. Show an accurate `Selected categories` confirmation, not a fake QA report.

| Test | Manual action / expected result |
|---|---|
| DISC-01 | Load extension/reload pyRevit; `VDC > Quality Control > Smart QA` appears; Project 01 button still works. |
| DISC-02 | Run on sample project; compare Doors/Windows counts to an independent Revit schedule or other explicit count, accounting for phase, options, groups and scope. Record expected and actual; reconcile differences. |
| DISC-03 | Select Doors and Windows together if present; selected keys and counts exactly match choices. Also select one only. |
| DISC-04 | Categories with instances but unsupported appear in inventory and cannot be selected for audit. Types and annotations do not inflate supported counts; loaded but unused types add no instances. |
| DISC-05 | Cancel selection or leave no categories; safe exit with no audit or CSV. |
| DISC-06 | Open blank project / no supported categories; clear message, no misleading pass. Test family doc or disabled button behavior as applicable. |

**Evidence:** `01-button-loaded.png`, `02-category-inventory.png`, `03-multi-category-selection.png`, `04-discovery-edge-case.png`. Capture independent counts in log. **Suggested commit:** `feat(qa): add model category discovery and selection`. **Gate:** user verifies inventory, counts and UI; mandatory tests pass or explicit waiver before M02.

### M02 — QA Rule Engine

**Goal:** Audit Doors and Windows using rules in section 6 and a simple interim output sufficient for validation.

**Deliverables:** extraction module, stable built-in mapping, type cache, read states, registry and pure rule evaluators, duplicate index, status/severity model, structured run summary. Provide minimal output of exact IDs and rule IDs; full reporting follows M03. Isolate per-element failures safely from this phase.

| Test | Manual or automated action / expected result |
|---|---|
| RULE-01 | On a test door, set instance Mark empty via Revit UI. ID-001 FAIL/ERROR on that ID. Repeat on a window. Restore afterwards. |
| RULE-02 | Set two same-category instances to a unique test Mark (e.g. QA-DUP-01). Both get ID-002 FAIL/WARNING; blank Marks do not enter the duplicate group. |
| RULE-03 | Set identical test Mark on one Door and one Window, with no same-category duplicate. No ID-002 finding for those IDs if the index is complete. |
| RULE-04 | Test trim/case normalization, Unicode and preservation of leading zeros with pure fixtures; validate through UI where feasible. |
| RULE-05 | Verify positive Width/Height values against the sample type or instance properties and units. No DIM failure for the corresponding valid readings. |
| RULE-06 | Missing or unreadable dimensions → DIM-001/003 NOT_EVALUATED/REVIEW; dependent positivity rule SKIPPED, never 0 fabricated. Use compatible controlled family only if practical, otherwise pure fixtures and record manual test as NOT RUN. |
| RULE-07 | Zero, negative and non-finite dimension inputs → expected invalid/unreadable result (non-positive finite → FAIL/ERROR; non-finite → unavailable REVIEW). Use synthetic fixtures if Revit constraints prohibit such values; do not force invalid geometry. |
| RULE-08 | Invalid/unresolved type ID vs type lookup exception produce distinct expected results; use fixtures if Revit cannot create such an instance. |
| RULE-09 | Simulate one unreadable Mark; observed duplicates remain FAIL, apparently unique Marks are NOT_EVALUATED. Verify no false PASS. |
| RULE-10 | Audit Doors only; no Windows evaluated. Then both; per-category counts and findings reconcile, exact seeded IDs found. |

**Evidence:** `05-door-missing-mark.png`, `06-duplicate-marks.png`, `07-window-validation.png`, `08-dimension-validation.png`, plus unit test output and IDs of seeded defects. Where fixtures are used, label evidence `UNIT TEST`, not `REVIT VERIFIED`. **Suggested commit:** `feat(qa): implement category-aware validation engine`. **Gate:** real in-Revit core Mark and positive-dimension checks verified for both categories, fixture edge cases tested, remaining manual gaps explicitly documented.

### M03 — Report & CSV Export (functional MVP)

**Goal:** End-to-end usable auditor with visible QA results, navigation and export.

**Deliverables:** report layout, metrics, clickable native IDs, full CSV schema v1, save dialog, safe writer, success/error messages, header-only behavior. README draft with installation/use and sample evidence.

| Test | Action / expected result |
|---|---|
| REP-01 | Run audit with known seeded defects; severity counts, rule counts, distinct affected elements and total findings reconcile with underlying rows. |
| REP-02 | Click a finding; correct element selected/shown in source model, or a clearly documented navigation limitation. No model change. |
| CSV-01 | Save CSV and import into Excel via From Text/CSV. Header order matches contract; data-row count equals total findings, IDs and dimension values match report. |
| CSV-02 | Test Unicode (e.g. accented family name), commas, double quotes, multiline values, 64-bit IDs, leading zeros, and formula-trigger strings with safe synthetic fixtures; round-trip parse and confirm no formula execution. |
| CSV-03 | Cancel save; no file created and report remains accessible. |
| CSV-04 | Existing/locked/unwritable destination; no silent overwrite, previous content preserved, controlled error and retry/cancel. |
| CSV-05 | Zero-finding fixture/clean controlled scope; correct explicit report, header-only CSV if requested. |
| REP-03 | Force report limit with synthetic data; displayed rows are labeled as preview, CSV contains full results. |

**Evidence:** `09-audit-summary.png`, `10-element-navigation.png`, `11-save-csv-dialog.png`, `12-csv-in-excel.png`, `13-zero-findings.png` (if reproducible). Store only synthetic or sanitized example CSV in Git, if approved. **Suggested commit:** `feat(qa): add audit report and safe CSV export`. **Gate:** user demonstrates the complete flow from button to Excel; critical safety and data integrity tests pass. At this point a functional prototype exists, not a production-certified auditor.

### M04 — Safety & Edge Cases

**Goal:** Consolidate reliable behavior and demonstrate boundaries of the MVP.

**Deliverables:** expanded test harness, controlled exception cases, cancellation/progress, diagnostic summary, defensive input/output handling, explicit limitations and measured timings.

| Test | Action / expected result |
|---|---|
| SAFE-01 | Compare selected parameter values and document state before/after multiple audits. Source review finds no model-write paths. |
| SAFE-02 | Simulate an extraction or rule exception: known remaining evaluations continue; failure/coverage is explicit, no false PASS. |
| SAFE-03 | Simulate an incomplete category scan: pending elements accounted for; incomplete report labeled; export requires explicit confirmation. |
| SAFE-04 | Cancel mid-run in a sufficiently long test, no normal successful audit or default partial CSV. |
| SAFE-05 | Validate no active document/family/empty cases; document if Revit disables the button before the script can run. |
| SAFE-06 | Use a linked model test if available; linked instances are excluded and host scope stated. Groups and design options behavior checked or disclosed. |
| SAFE-07 | HTML injection and CSV injection tests with synthetic strings; output remains text, not executable markup/formulas. |
| SAFE-08 | Time repeated runs, record model size, duration and findings; no silent truncation, no unexplained discrepancies. |
| SAFE-09 | Run same scope twice on unchanged model; findings deterministic apart from run metadata. |

**Evidence:** `14-read-only-verification.png`, `15-incomplete-audit.png`, `16-cancellation.png`, `17-safety-tests.png`; unit test logs and timing table. **Suggested commit:** `test(qa): harden validation and verify edge cases` or split implementation and tests into accurate commits. **Gate:** no unresolved critical issues; noncritical unsupported edge cases explicitly documented.

### M05 — Configurable Rules

**Goal:** Enable the user to choose rule sets and project policies without altering the button code.

**Deliverables:** rule selection dialog, default and alternative profile, validated optional local declarative config, profile version in report, configured required text parameters by category, stable identities. Keep UI native pyRevit. No eval/exec, dynamic Python loading from user-provided profiles, external execution, arbitrary regex or unrestricted rules.

**Proposed first implementation:** `Default` (existing rules) and `Identity Only` (ID-001 to ID-003), plus selectable rules. Optional `Custom` profile with a small JSON schema validated before execution, if feasible in IronPython. Duplicate policy may offer `CATEGORY` and `DISABLED`; `ALL_SELECTED_CATEGORIES` only if explicitly implemented, disclosed and tested. Do not silently change the M02 default. For custom required text, support an allowlisted built-in identity and/or shared parameter GUID validated against selected categories, instance/type scope explicit. Document unknown GUID, missing binding, storage mismatch and policy severity. Never rely only on display name. Custom IDs unique and stable; no type edits. If custom parameters cannot be verified in Revit, report as implemented but not fully tested; do not claim complete feature coverage or advance without a waiver.

**Profile validation:** reject unknown rule IDs, conflicting duplicate definitions, unsupported categories, invalid GUIDs, malformed JSON, unsupported schema versions and impossible combinations. Rule dependency handling: enabling DIM-002/004 automatically requires the corresponding availability evaluation or disables the dependent rule with an explicit message. Empty rule selection cancels the audit. A missing profile file must not silently substitute defaults while claiming the custom profile was applied.

| Test | Action / expected result |
|---|---|
| CFG-01 | Run `Default` and `Identity Only` on same model. Differences match enabled rules; no change to source model. |
| CFG-02 | Disable Duplicate Mark; verify rule absent from evaluation denominator and report, not counted as PASS. |
| CFG-03 | Select invalid/empty configuration; reject gracefully with reason. |
| CFG-04 | Create test shared text parameter manually and bind to supported category if custom feature implemented; verify non-empty, empty, missing and wrong-scope cases. |
| CFG-05 | Repeat profile across different document or localized UI; no accidental name match or stale cached IDs. |

**Evidence:** `18-rule-selection.png`, `19-default-profile.png`, `20-custom-profile.png` (only if implemented and tested), `21-profile-validation.png`. **Suggested commit:** `feat(qa): add configurable validation profiles`. **Gate:** profile selection, policy differences and validation verified; configuration features not supported by actual implementation are not advertised.

### M06 — Portfolio Release

**Goal:** Reproducible project release with truthful technical documentation and evidence.

**Deliverables:** completed README, CHANGELOG, test matrix and validation log, sanitized screenshots, extension icon (optional), clean installation procedure, architecture overview, rule and CSV data dictionaries, known limitations and roadmap. Prepare root README addition and shared portfolio handoff for user review; do not overwrite historical shared context. Verify the current repo before claiming state of any other project.

| Test | Acceptance criterion |
|---|---|
| REL-01 | Clean extension registration/reload on installed Revit 2024.3 / pyRevit 7.1; import and end-to-end audit reproduced. |
| REL-02 | Existing Project 01/02 buttons remain unaffected; confirm other tools as available without claiming untested ones. |
| REL-03 | README matches actual implemented rules, tested cases, limitations, exact setup and screenshot files. |
| REL-04 | Git diff reviewed; no tracked RVT, client data, secret, local path or unrelated changes. |
| REL-05 | Mandatory criteria accounted for; pending/waived cases identified; user explicitly approves publication and any merge. |

**Evidence:** `22-final-workflow.png`, `23-final-csv.png`, approved validation log, actual Git hashes. **Suggested commit:** `docs(qa): document release and verified test results`. Suggested release label `v1.0.0` only if user chooses versioning and criteria are met; otherwise describe as portfolio prototype. Merge and push only after explicit approval. **Gate:** user approves release, validates docs and authorizes publication. No production-readiness claim without further real-model validation.

## 11. Test model and evidence management

### 11.1 Controlled test setup

Keep the original Autodesk sample unchanged. Create a separate local copy and capture baseline inventory and relevant IDs before any manual edits. Use reversible, documented test inputs with a unique prefix (`QA-TEST-...`) to avoid accidental collisions. Record original values and the exact affected IDs, manually seed defects in Revit, then restore values or discard the test copy after validation. Revit may reject some invalid dimension/type states; do not bypass constraints. Use pure fixtures and label the coverage accurately.

For independent count comparison, Revit schedules must have equivalent filters, phasing, design options, grouping/itemization and link inclusion as the tool. A schedule discrepancy is a debugging finding, not evidence by itself that either side is wrong. The Project 01 historical count of 16 doors is a reference only; measure the actual test model in Project 04.

### 11.2 Evidence types and statuses

- `REVIT MANUAL`: user ran the actual button in Revit, with screenshot or recorded observation and model context.
- `UNIT TEST`: pure rules/serialization executed with deterministic fixtures; not a Revit integration test.
- `STATIC REVIEW`: source inspection/compatibility check; not runtime evidence.
- `NOT RUN`: not yet executed; `BLOCKED`: cannot execute due to a known prerequisite; `FAIL`: expected result not met; `PASS`: verified against expected; `WAIVED`: explicit user acceptance of an untested/failed noncritical criterion (retain original outcome and reason).

Automated tests should use the same rule functions as the button, not duplicate logic in fixtures. If tests run under CPython instead of IronPython, record this explicitly; it does not prove IronPython compatibility. Test pure functions separately from imports requiring Autodesk API. Do not introduce a dependency installation just to run tests without permission.

### 11.3 Screenshot protocol

Store approved screenshots in `04-bim-smart-qa/screenshots/` using names from milestones (adapt if test order changes; update the log). Capture enough context to see the button, scope, observed IDs, output or Excel rows. Crop or redact sensitive paths, project names and client data; no personal information. Screenshots are not generated by the agent as evidence. Do not create dummy image files. User may provide multiple images per test; link them in the validation log. Actual values must match the images. Use Markdown relative links only after verifying the files exist.

### 11.4 Validation log template (copy per test)

```markdown
## M__ / TEST-ID — Short title
- Date (local / UTC):
- Tester:
- Evidence type: REVIT MANUAL | UNIT TEST | STATIC REVIEW
- Revit / pyRevit / runtime (or test interpreter):
- Branch / tested commit or working tree identifier:
- Test model (sanitized label):
- Preconditions and test element IDs:
- Steps performed:
- Expected result:
- Actual result:
- Status: NOT RUN | BLOCKED | FAIL | PASS
- Screenshot / command output / other evidence:
- Limitations or defect reference:
- User waiver (if any, date and reason):
```

### 11.5 Gate sign-off template

```markdown
## Milestone M__ — Sign-off
- Deliverables implemented:
- Files changed:
- Automated tests executed and results:
- Revit manual tests executed and results:
- Mandatory criteria outstanding:
- Known issues / limitations / approved waivers:
- Screenshot references:
- Tested revision:
- User decision: APPROVED | CHANGES REQUIRED | BLOCKED
- User approval date:
- Commit hash (after authorized commit):
- Push / merge status (only if performed):
- Next milestone: M__ (not started until approved)
```

## 12. Documentation deliverables and release checklist

The README (English) should include: project overview and motivation, environment and prerequisites, installation/reload instructions, workflow with real screenshots, supported categories and rule matrix, scope and exclusions, output/CSV schema, sample model testing results, safety guarantees and caveats, architecture, roadmap and learning outcomes. Distinguish `Implemented`, `Verified in Revit`, `Verified with fixtures`, `Not tested`, and `Planned`. No fake badges or unverifiable performance numbers.

`docs/TEST_PLAN.md` may refer to this guide's test IDs and extract operational test steps. `docs/VALIDATION_LOG.md` is the live evidence register; do not change expected results to match failures without documenting a justified requirement change. `docs/DECISIONS.md` records date, decision, rationale, alternatives, consequences and user approval for material deviations. `CHANGELOG.md` records changes per approved milestone. The shared handoff at release must contain status, branch/hash, source paths, API lessons, verified and pending tests, and next-project dependencies.

### Definition of done

- [ ] Extension loads and existing tools are preserved.
- [ ] Supported category discovery and multi-select work with measured sample-model counts.
- [ ] Doors and Windows core rules run, with known seeded defects correctly reported.
- [ ] Stable IDs, type/instance sourcing, rule applicability and coverage states are documented and verified appropriately.
- [ ] Report totals and CSV rows reconcile; navigation and CSV import tested in Revit/Excel.
- [ ] Cancellation, file errors and partial execution handled safely; model remains read-only.
- [ ] Configurable rule selection and approved profile features verified or explicitly scoped/waived.
- [ ] All acceptance results recorded with real evidence; no critical known defect unresolved.
- [ ] README, test log, screenshots and changes reviewed; no sensitive data in tracked files.
- [ ] User approves release and explicitly authorizes Git actions; actual commit/merge status recorded.

## 13. Future roadmap (not authorized for implementation now)

| Enhancement | Rationale / prerequisite |
|---|---|
| Walls, Floors, Rooms, Furniture and MEP rules | Define discipline-specific applicability, semantics and tests before adding support. |
| Active view / selected elements / levels | Explicit scope, duplicate-domain choice and clear coverage metrics. |
| Richer required parameter profiles | Stable GUID/document identity, unit-aware rules, type-vs-instance requirements. |
| Linked model audits | Document identity, link instances/transforms as appropriate, linked navigation and deduplication strategy. |
| Audit summary export and comparison | Separate run-level records, persistent model identity policy, rule-version compatibility. |
| Power BI dashboard | Reliable run and findings datasets; no health score without a justified methodology. |
| BCF / IDS | Evaluate standards, interoperability and mapping; not equivalent to generic parameter checks. |
| Advanced WPF interface | Only after core workflow and rule semantics are stable. |

## 14. Technical reference sources

Primary portfolio source (inspect current local checkout before coding):

- Repository: https://github.com/hgalvis97/BIM_AUTOMATION_PORTFOLIO
- Project 01 script, historical path: `01-bim-model-qa/src/VDCTools.extension/VDC.tab/Quality Control.panel/Model QA.pushbutton/script.py`
- Shared context source: `BIM_AUTOMATION_PROJECT_CONTEXT_UPDATED.md`, v2.0, 2026-11-24.

API references for implementation and review:

- Autodesk Revit 2024 Developer Guide — Applying Filters: https://help.autodesk.com/cloudhelp/2024/ENU/Revit-API/files/Revit_API_Developers_Guide/Basic_Interaction_with_Revit_Elements/Filtering/Revit_API_Revit_API_Developers_Guide_Basic_Interaction_with_Revit_Elements_Filtering_Applying_Filters_html.html
- Autodesk Revit 2024 Developer Guide — Getting filtered elements or element IDs: https://help.autodesk.com/cloudhelp/2024/ENU/Revit-API/files/Revit_API_Developers_Guide/Basic_Interaction_with_Revit_Elements/Filtering/Revit_API_Revit_API_Developers_Guide_Basic_Interaction_with_Revit_Elements_Filtering_Getting_filtered_elements_or_element_ids_html.html
- Revit API Docs 2024: https://www.revitapidocs.com/2024/
- pyRevit extensions: https://docs.pyrevitlabs.io/latest/extensions/
- pyRevit input and forms: https://docs.pyrevitlabs.io/latest/build-extensions/scripting/input-and-forms/
- pyRevit output: https://docs.pyrevitlabs.io/build-extensions/scripting/output/
- pyRevit source: https://github.com/pyrevitlabs/pyRevit

The Autodesk filtering and pyRevit extension/forms/output references were consulted when drafting this guide; pyRevit's online docs may describe a newer build than the local 7.1 installation. Verify actual signatures and import behavior locally. No current repository inspection or Revit execution was performed for this guide.

## 15. Initial prompt for the development agent

Copy this prompt when starting a new coding session with this guide available:

> We are starting Project 04 — BIM Smart QA Auditor, in the BIM_AUTOMATION_PORTFOLIO repository. Read `PROJECT_04_BIM_SMART_QA_MASTER_GUIDE.md` (or `04-bim-smart-qa/docs/MASTER_GUIDE.md` if it has been copied there) and the shared BIM project context. Follow the guide as the product specification and phase-gated execution contract. Use Autodesk Revit 2024.3, pyRevit 7.1 and IronPython. Keep the model read-only, the extension independent, and previous projects untouched. Communicate in Spanish; write code, UI, README and commits in English. Start with M00 only: inspect the actual repository and environment, identify conflicts or blockers, propose the exact file/branch setup, and provide the preflight checklist. Do not start M01 until I approve M00. For every milestone, implement only its scope, run available static/unit tests, give me reproducible Revit validation steps, expected results and screenshot filenames, and wait for my evidence and explicit approval before moving on. Do not claim successful Revit testing or commit/push/merge without evidence and authorization. Maintain the validation log and README according to actual outcomes. If a material design change is necessary, explain it and request approval.

## 16. Design decisions and open verification points

The user approved the overall concept and phase roadmap in the planning conversation. The following are concrete defaults specified in this guide to eliminate ambiguity for the agent, not claims of already-tested implementation:

| Decision | Default / reason |
|---|---|
| D-01 | Markdown master guide and M00 preflight: agent-friendly, versionable, avoids unverified environment assumptions. |
| D-02 | Doors + Windows initial support; other discovered categories visible but not selectable for auditing. |
| D-03 | Category-based duplicate Mark scope, case-insensitive trimmed comparison; consistent and explicit, can later be changed by profile. |
| D-04 | Separate execution status from evaluation status and severity; missing/unreadable parameters are REVIEW, not invented failures or PASS. |
| D-05 | Stable rule IDs and fixed CSV v1 schema, UTF-8 BOM, safe text serialization and explicit export location. |
| D-06 | `lib/smartqa/` within the extension; confirm module imports in installed pyRevit. |
| D-07 | Built-in forms first, 500-row report preview limit, complete export; configurable later if appropriate. |
| D-08 | No automatic correction, no transactions, no external dependencies; manual testing only on dedicated local sample copy. |
| D-09 | User approval gates, no unattended commits/push/merge; real screenshots supplied by user. |
| D-10 | M05 bounded custom configuration; detailed profile options and custom parameter coverage must be validated before release. |

**Pending M00/M01 verification:** actual repo state and clean branch, actual IronPython runtime, pyRevit extension loading/imports, model copy and supported-category counts. **Pending M02/M03 verification:** Revit built-in width/height parameter identities for actual families, storage/spec behavior, 64-bit ID handling/link navigation, encoding and save mechanics. **Pending M04/M05 verification:** cancellation and larger-model behavior, custom rules and cross-model profile validity. These are implementation checks, not missing user requirements that prevent preparing the master guide. If a default conflicts with the actual environment, record the problem and present a narrowly scoped alternative before changing the agreed design.

---

**End of master guide.** Project status remains PLANNED until the agent implements and the user validates the phases. Start at M00.
