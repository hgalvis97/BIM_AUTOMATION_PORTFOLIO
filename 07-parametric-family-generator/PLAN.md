# Project 07 — Parametric Family Generator

**Development Plan v4.0** | 2026-12-11 | **Status: PLANNED**
**Branch propuesta:** `feature/07-parametric-family-generator`
**Entorno:** Revit 2024.3 (interfaz española), pyRevit 7.1, IronPython, Windows, VS Code, Git/GitHub.

> Este es un plan de implementación y aprendizaje, no un registro de funcionalidades ejecutadas. Las reglas, fixtures y nombres de carpeta son propuestas; validar el repositorio y los overloads de API al iniciar.

## 1. Business case and objective

Los catálogos de productos con variantes dimensionales requieren crear tipos repetitivos y verificar su comportamiento geométrico.

**Goal:** Generar diez tipos paramétricos de mobiliario desde CSV, validar dimensiones y geometría y cargar una copia RFA en un proyecto de prueba.

**User:** BIM Coordinator / VDC Specialist / BIM Content Manager (caso de uso ilustrativo). El valor se medirá con resultados reproducibles, no con promesas de ahorro.

## 2. MVP scope and exclusions

Crear tipos dentro de una semilla existente (no afirmar geometría creada por código en el MVP). Validar CSV completo antes de escribir; nombres únicos; convertir mm a unidades internas; crear tipos, regenerar, comprobar valores; SaveAs en carpeta de salida; abrir copia y cargar/colocar tipos en RVT. No modificar semilla ni reemplazar familias ya cargadas. Un flujo separado posterior podrá generar RFA desde RFT y geometría simple.

**Advanced backlog (fuera de Definition of Done del MVP):** Extensión A01: crear FamilyDocument desde RFT con extrusión básica; A02: planos de referencia, cotas etiquetadas y restricciones paramétricas; A03: categorías específicas, fórmulas, catálogos de tipos y familias anidadas. Cada extensión exige pruebas propias; no bloquea checkpoint 02.

## 3. Test environment and prerequisites

Crear o conseguir legalmente una RFA semilla de Revit 2024 (cabinet/table/Generic Model), con Width, Height y Depth como parámetros de longitud de tipo editables y planos de referencia/restricciones ya probados. Flexionar manualmente tamaños mínimos, medios y máximos; registrar rango seguro. Preparar 10 filas válidas, tres inválidas y un RVT desechable; evitar familias hosted inicialmente.

El primer paso local es verificar versión y ruta del entorno, crear copias de prueba y registrar baseline esperado. Los fixtures CSV/JSON se pueden versionar; los archivos Revit y datos privados no. No avanzar a escritura sobre modelos de producción.

## 4. Repository layout and architecture

Estructura propuesta; adaptar al árbol existente sin alterar otros proyectos. Los nombres de módulos pueden prefijarse para evitar colisiones entre extensiones.

```text
07-parametric-family-generator/
  README.md
  src/FamilyGeneratorTools.extension/VDC.tab/Content Tools.panel/Parametric Family Generator.pushbutton/
    script.py
  src/FamilyGeneratorTools.extension/lib/                 # módulos con prefijo único, evitar colisiones
  config/                        # reglas de ejemplo y schema
  examples/                      # CSV/JSON sintéticos sanitizados
  tests/                         # pure tests + manual_test_plan.md
  screenshots/                   # evidencias verificadas
  sample-models/                 # RFA/RVT locales, no versionados
  outputs/                       # archivos locales, no versionados
```

`catalog.py` valida filas y límites; `seed_reader.py` resuelve parámetros por identidad configurada y verifica tipo de dato y editabilidad; `type_generator.py` ejecuta Transaction con FamilyManager.NewType, CurrentType, Set y UnitUtils.ConvertToInternalUnits(..., UnitTypeId.Millimeters); Document.Regenerate cuando proceda; `verify.py` relee valores en copia y gestiona comprobaciones locales. Para carga, distinguir overload de LoadFamily desde archivo (probar transacción del destino) y desde documento de familia (destino no modificable según requisitos del overload). MVP carga desde copia guardada y usa política de no overwrite. No ignorar warnings de restricciones; rollback ante error crítico.

## 5. Input/output data contracts

`input/catalog.csv`: type_name,width_mm,height_mm,depth_mm,content_code opcional. Ejemplo: CAB_600x800x500,600,800,500,CAB-0600. `config/seed_mapping.json`: parameter identities, min/max mm, tolerance_mm=0.1 de ejemplo, seed_revision, naming_pattern. `generated_types.csv`: run_id, type_name, requested_width_mm, actual_width_mm, ... , status, error. Manifest vincula hash semilla, CSV y copia; los tipos semilla existentes se conservan y se distinguen del conteo de diez nuevos.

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

### M01 — Seed family and manual flexing

- **Build:** Preparar semilla, revisar referencias, cotas, parámetros y rangos; documentar instrucciones para reproducirla localmente.
- **Test:** Flexionar mínimo, medio y máximo; revisar propiedades, vistas y errores.
- **Acceptance:** Semilla válida en Revit con dimensiones controladas; si no, bloquear creación de tipos real.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`07-m01-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `docs(p07): define and validate parametric seed`

### M02 — Catalog parsing and preflight

- **Build:** Implementar parser CSV y validación de columnas, decimales, rango, finitud, duplicados y nombres existentes; generar preview de diez filas.
- **Test:** CSV válido, duplicado, negativos, NaN y columna faltante.
- **Acceptance:** Solo datos válidos pasan; fallo de preflight no escribe.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`07-m02-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p07): validate dimensional type catalog`

### M03 — Transactional type generation

- **Build:** Resolver parámetros, crear tipos y asignar dimensiones convertidas dentro de transacción; regenerar y verificar valores.
- **Test:** Crear dos tipos primero; error inducido tras primer tipo; después diez válidos.
- **Acceptance:** Rollback sin nuevos tipos en fallo; diez tipos nuevos exactos en corrida válida.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`07-m03-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p07): generate family types from catalog`

### M04 — Save and verify geometry

- **Build:** Guardar copia, reabrir; comparar valores con tolerancia y revisar geometría en planta, alzado y 3D; detectar warnings.
- **Test:** Revisar los diez tipos y flexión de extremos; comprobar hash de semilla.
- **Acceptance:** Diez tipos con valores correctos; geometría comprobada en casos documentados y sin errores críticos conocidos.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`07-m04-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p07): verify generated family types and save copy`

### M05 — Load and place test instances

- **Build:** Cargar copia en RVT local, verificar FamilySymbol y colocar instancias de tipos representativos mediante interfaz o API validada.
- **Test:** Cargar en proyecto vacío y probar conflicto de nombre; comparar dimensiones de instancia.
- **Acceptance:** Tipos disponibles y colocados según prueba; ningún reemplazo silencioso.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`07-m05-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p07): load generated family into test model`

### M06 — Publish and optional RFT exploration

- **Build:** Ejecutar suite, video CSV→familia→modelo y documentación. Si se decide, abrir milestone A01 separado para NewFamilyDocument/geometry.
- **Test:** Benchmark manual de creación de diez tipos; revisar alcance del video y evidencia.
- **Acceptance:** MVP publicado sin confundir tipos con geometría desde cero; checkpoint 02 preparado.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`07-m06-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `docs(p07): publish parametric type generation demo`

## 7. Test matrix

| ID | Scenario | Expected outcome | Actual status |
|---|---|---|---|
| P07-T01 | Semilla con tres extremos | Geometría válida antes de automatizar | NOT RUN |
| P07-T02 | Diez filas válidas | Diez nuevos tipos únicos | NOT RUN |
| P07-T03 | Duplicado, negativo, NaN, columna faltante | Preflight rechaza sin writes | NOT RUN |
| P07-T04 | Parámetro ausente, fórmula o no longitud | Error explícito antes de generar | NOT RUN |
| P07-T05 | Fallo inducido durante generación | Rollback verificado | NOT RUN |
| P07-T06 | Dimensiones en copia guardada | Diferencia <= tolerancia configurada | NOT RUN |
| P07-T07 | Carga y colocación de tipos representativos | Geometría visible y tipos correctos | NOT RUN |
| P07-T08 | Nombre existente/semilla hash | Sin overwrite y original intacto | NOT RUN |

Para cada prueba registrar: fecha, entorno, SHA, fixture y versión de esquema, pasos, expected, actual, PASS/FAIL/NOT RUN, evidencia y issue asociado. Para fallos inducidos, documentar mecanismo de prueba que no llegue a código de producción. Para writes comprobar originales y copias independientemente; no confundir rollback transaccional con recuperar archivos guardados.

## 8. Metrics and portfolio evidence

Tipos generados/verificados, desviación dimensional, casos de flexión exitosos, tiempo manual frente al flujo CSV completo.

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

Checkpoint 02: demostrar generación de tipos y alcance real. 10 puede indexar copias aprobadas; 11 recibe manifest de generación si se decide ampliar el esquema.

**Transfer template:** project/status; branch & SHA; actual paths; installed environment; implemented features; tests executed + evidence; limitations; API lessons; exported schemas + fixture location; next-project dependencies; decisions pending.

## 11. Technical references and learning agenda

- https://help.autodesk.com/cloudhelp/2024/PTB/Revit-API/files/Revit_API_Developers_Guide/Revit_Geometric_Elements/Family_Documents/Revit_API_Revit_API_Developers_Guide_Revit_Geometric_Elements_Family_Documents_Managing_family_types_and_parameters_html.html
- https://www.revitapidocs.com/2024/
- https://docs.pyrevitlabs.io/ (cuando aplique)

Consultar documentación de la versión 2024 y confirmar firmas en Revit local; las referencias no garantizan compatibilidad de todos los overloads. Después de cada milestone, explicar el flujo, revisar clases utilizadas, justificar decisiones de seguridad y anotar una lección que puedas explicar en entrevista.

## 12. Starter prompts

### ChatGPT — dedicated project

> Iniciemos **Project 07 — Parametric Family Generator**. Usa este plan, el roadmap maestro v4 y el contexto histórico del portafolio. Los proyectos 01–04 ya fueron desarrollados según mi actualización. Revisa el repo y la carpeta propuesta antes de afirmar su estado. Entorno: Revit 2024.3 (interfaz española), pyRevit 7.1, IronPython, Windows, VS Code, Git/GitHub. Empieza por M01; diferencia código implementado de pruebas reales. Explica en español; código, comentarios, UI y README en inglés. Trabaja con bloques completos y milestones comprobables. No modifiques otros proyectos ni publiques cambios sin mi autorización. Al finalizar, prepara el handoff y el checkpoint que corresponda.

### Codex Cloud — implementation task

> Implement Project 07 — Parametric Family Generator from this plan on its dedicated branch. Inspect the actual repository baseline; edit only `07-parametric-family-generator/`. Do not change shared/root files, merge, or claim Revit/Power BI runtime validation. Follow the specified contracts and milestone commits; use synthetic fixtures if upstream projects are not ready. Run available pure/static tests and report exact commands, outputs, limitations and remaining Windows/Revit or BI acceptance steps. Preserve existing source files and use safe transaction/file policies. Provide a concise handoff for local validation. Do not embed private portfolio context or employer communications in repository files.
