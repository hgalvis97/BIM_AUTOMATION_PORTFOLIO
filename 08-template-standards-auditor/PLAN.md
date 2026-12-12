# Project 08 — Revit Template Standards Auditor

**Development Plan v4.0** | 2026-12-11 | **Status: PLANNED**
**Branch propuesta:** `feature/08-template-standards-auditor`
**Entorno:** Revit 2024.3 (interfaz española), pyRevit 7.1, IronPython, Windows, VS Code, Git/GitHub.

> Este es un plan de implementación y aprendizaje, no un registro de funcionalidades ejecutadas. Las reglas, fixtures y nombres de carpeta son propuestas; validar el repositorio y los overloads de API al iniciar.

## 1. Business case and objective

Los modelos derivados de diferentes plantillas acumulan diferencias en vistas, filtros y parámetros que afectan la documentación y coordinación.

**Goal:** Comparar un RVT de prueba con un estándar versionado y reportar diferencias de configuración sin modificar archivos.

**User:** BIM Coordinator / VDC Specialist / BIM Content Manager (caso de uso ilustrativo). El valor se medirá con resultados reproducibles, no con promesas de ahorro.

## 2. MVP scope and exclusions

Inventario de View Templates, tipos de vistas y una propiedad comparable por tipo (p. ej. escala donde aplica); filtros por nombre, categorías y regla simple soportada; shared project parameters por GUID, binding y categorías. Comparar contra JSON explícito o baseline exportado y revisado. Reportar MISSING, MISMATCH, PASS, EXTRA, NOT_EVALUATED/ERROR. No comparar IDs entre documentos ni aplicar cambios.

**Advanced backlog (fuera de Definition of Done del MVP):** Unidades, estilos de línea, schedules, reglas complejas, mayor cobertura de propiedades y prueba de apertura RTE directa.

## 3. Test environment and prerequisites

Preparar reference.rvt y target.rvt, ambos locales no workshared. Crear tres View Templates (dos de planta y uno 3D, por ejemplo), dos filtros y un shared project parameter de tipo texto con categorías y binding conocidos. Duplicar referencia y eliminar/alterar elementos específicos para producir desviaciones conocidas. En MVP usar RVT derivados de plantillas, no prometer acceso directo a RTE.

El primer paso local es verificar versión y ruta del entorno, crear copias de prueba y registrar baseline esperado. Los fixtures CSV/JSON se pueden versionar; los archivos Revit y datos privados no. No avanzar a escritura sobre modelos de producción.

## 4. Repository layout and architecture

Estructura propuesta; adaptar al árbol existente sin alterar otros proyectos. Los nombres de módulos pueden prefijarse para evitar colisiones entre extensiones.

```text
08-template-standards-auditor/
  README.md
  src/TemplateAuditTools.extension/VDC.tab/Content Tools.panel/Revit Template Standards Auditor.pushbutton/
    script.py
  src/TemplateAuditTools.extension/lib/                 # módulos con prefijo único, evitar colisiones
  config/                        # reglas de ejemplo y schema
  examples/                      # CSV/JSON sintéticos sanitizados
  tests/                         # pure tests + manual_test_plan.md
  screenshots/                   # evidencias verificadas
  sample-models/                 # RFA/RVT locales, no versionados
  outputs/                       # archivos locales, no versionados
```

`snapshot.py` obtiene View.IsTemplate, ViewType, parámetros compatibles y ParameterFilterElement; `bindings.py` recorre Document.ParameterBindings, resuelve shared definitions por GUID y enumera categorías; `compare.py` trabaja con snapshots normalizados; `report.py` exporta. Identidades: template name + view type; filter name y categoría estable; shared GUID; no inferir equivalencia solo por nombre. Para filtros fuera de las reglas soportadas, marcar NOT_EVALUATED. Abrir referencia/target cerrados solo si es necesario, cerrar sin guardar y no cerrar el activo.

## 5. Input/output data contracts

`config/template_standard.json`: schema_version, standard_id/version, templates[{key,name,view_type,properties}], filters[{key,name,categories,rule}], project_parameters[{guid,name,binding,categories,data_type}]. `template_inventory.csv`, `filter_inventory.csv`, `binding_inventory.csv` con audit_run_id, document_key, component_key y propiedades evaluadas; `template_findings.csv`: audit_run_id, document_key, component_kind, component_key, rule_id, expected, actual, result, severity, message. Manifest incluye baseline revision y alcance. Para comparación histórica, document_key lo define fixture/usuario; no usar ElementId como identidad entre documentos.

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

### M01 — Standard definition and fixtures

- **Build:** Definir las propiedades comparables y casos de referencia; preparar JSON y parser.
- **Test:** Validar JSON y comparar referencia con matriz manual.
- **Acceptance:** Estándar versionado, campos esperados y alcance explícito.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`08-m01-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p08): define template standards schema`

### M02 — View template and filter inventory

- **Build:** Recolectar View.IsTemplate, ViewType y propiedad soportada; extraer filtros, categorías y regla simple.
- **Test:** Contrastar tres plantillas y dos filtros con Manage View Templates y Filters.
- **Acceptance:** Inventario correcto; regla no soportada marcada como tal.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`08-m02-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p08): inventory view templates and filters`

### M03 — Project parameter bindings

- **Build:** Extraer shared parameters, GUID, instance/type binding y categorías; tratar no compartidos como alcance limitado.
- **Test:** Probar GUID diferente con mismo nombre, binding diferente y categorías faltantes.
- **Acceptance:** Identidades y categorías correctas; no falsas coincidencias.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`08-m03-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p08): inspect project parameter bindings`

### M04 — Standards comparison and export

- **Build:** Normalizar snapshots, comparar presencia y propiedades, emitir hallazgos y resumen con denominator explícito.
- **Test:** Auditar reference contra su estándar; auditar target con cambios controlados.
- **Acceptance:** Reference sin desviaciones para reglas evaluadas; target reproduce desviaciones conocidas.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`08-m04-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p08): compare project standards and export findings`

### M05 — Error handling and repeatability

- **Build:** Manejar archivos inválidos, tipos no soportados y errores parciales; comprobar cierre y no writes.
- **Test:** Repetir dos corridas y comparar hallazgos ignorando run_id/tiempo; comprobar hashes.
- **Acceptance:** Resultados deterministas, archivos intactos y estados no evaluados visibles.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`08-m05-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `test(p08): validate audit reproducibility`

### M06 — Acceptance and handoff

- **Build:** Documentar matriz, fixtures y limitaciones; congelar contrato de cambios para 09.
- **Test:** Suite completa, evidencia manual y CSV sanitizado.
- **Acceptance:** README y handoff; no se promete cobertura completa de Transfer Project Standards.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`08-m06-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `docs(p08): publish template audit workflow`

## 7. Test matrix

| ID | Scenario | Expected outcome | Actual status |
|---|---|---|---|
| P08-T01 | Referencia conforme | PASS en reglas evaluadas | NOT RUN |
| P08-T02 | View Template eliminado | MISSING | NOT RUN |
| P08-T03 | Escala o propiedad soportada distinta | MISMATCH | NOT RUN |
| P08-T04 | Filtro renombrado o categoría distinta | MISSING/EXTRA o MISMATCH | NOT RUN |
| P08-T05 | GUID/binding/categorías diferentes | MISMATCH sin false match | NOT RUN |
| P08-T06 | Regla no soportada | NOT_EVALUATED, no PASS | NOT RUN |
| P08-T07 | Archivo inválido/cancelación | Error claro; sin cambios | NOT RUN |
| P08-T08 | Repetición y hash | Resultados consistentes y fuentes intactas | NOT RUN |

Para cada prueba registrar: fecha, entorno, SHA, fixture y versión de esquema, pasos, expected, actual, PASS/FAIL/NOT RUN, evidencia y issue asociado. Para fallos inducidos, documentar mecanismo de prueba que no llegue a código de producción. Para writes comprobar originales y copias independientemente; no confundir rollback transaccional con recuperar archivos guardados.

## 8. Metrics and portfolio evidence

Componentes inventariados, reglas evaluadas/no evaluadas, desviaciones confirmadas y tiempo de auditoría; cumplimiento = PASS/(PASS+MISSING+MISMATCH) para reglas requeridas, no contar EXTRA informativo.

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

09 usa estándar, snapshots y hallazgos para plan de cambios. 11 consume template_findings y manifest. Definir y congelar contrato antes de integración.

**Transfer template:** project/status; branch & SHA; actual paths; installed environment; implemented features; tests executed + evidence; limitations; API lessons; exported schemas + fixture location; next-project dependencies; decisions pending.

## 11. Technical references and learning agenda

- https://help.autodesk.com/cloudhelp/2024/PTB/Revit-API/files/Revit_API_Developers_Guide/Basic_Interaction_with_Revit_Elements/Views/Revit_API_Revit_API_Developers_Guide_Basic_Interaction_with_Revit_Elements_Views_View_Templates_html.html
- https://help.autodesk.com/cloudhelp/2024/ENU/Revit-API/files/Revit_API_Developers_Guide/Basic_Interaction_with_Revit_Elements/Views/Revit_API_Revit_API_Developers_Guide_Basic_Interaction_with_Revit_Elements_Views_View_Filters_html.html
- https://docs.pyrevitlabs.io/ (cuando aplique)

Consultar documentación de la versión 2024 y confirmar firmas en Revit local; las referencias no garantizan compatibilidad de todos los overloads. Después de cada milestone, explicar el flujo, revisar clases utilizadas, justificar decisiones de seguridad y anotar una lección que puedas explicar en entrevista.

## 12. Starter prompts

### ChatGPT — dedicated project

> Iniciemos **Project 08 — Revit Template Standards Auditor**. Usa este plan, el roadmap maestro v4 y el contexto histórico del portafolio. Los proyectos 01–04 ya fueron desarrollados según mi actualización. Revisa el repo y la carpeta propuesta antes de afirmar su estado. Entorno: Revit 2024.3 (interfaz española), pyRevit 7.1, IronPython, Windows, VS Code, Git/GitHub. Empieza por M01; diferencia código implementado de pruebas reales. Explica en español; código, comentarios, UI y README en inglés. Trabaja con bloques completos y milestones comprobables. No modifiques otros proyectos ni publiques cambios sin mi autorización. Al finalizar, prepara el handoff y el checkpoint que corresponda.

### Codex Cloud — implementation task

> Implement Project 08 — Revit Template Standards Auditor from this plan on its dedicated branch. Inspect the actual repository baseline; edit only `08-template-standards-auditor/`. Do not change shared/root files, merge, or claim Revit/Power BI runtime validation. Follow the specified contracts and milestone commits; use synthetic fixtures if upstream projects are not ready. Run available pure/static tests and report exact commands, outputs, limitations and remaining Windows/Revit or BI acceptance steps. Preserve existing source files and use safe transaction/file policies. Provide a concise handoff for local validation. Do not embed private portfolio context or employer communications in repository files.
