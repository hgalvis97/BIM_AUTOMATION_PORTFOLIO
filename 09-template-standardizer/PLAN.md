# Project 09 — Revit Template Standardizer

**Development Plan v4.0** | 2026-12-11 | **Status: PLANNED**
**Branch propuesta:** `feature/09-template-standardizer`
**Entorno:** Revit 2024.3 (interfaz española), pyRevit 7.1, IronPython, Windows, VS Code, Git/GitHub.

> Este es un plan de implementación y aprendizaje, no un registro de funcionalidades ejecutadas. Las reglas, fixtures y nombres de carpeta son propuestas; validar el repositorio y los overloads de API al iniciar.

## 1. Business case and objective

La configuración manual de estándares repetidos en nuevos proyectos produce inconsistencias, dependencias omitidas y retrabajo.

**Goal:** Aplicar un conjunto acotado de estándares a una copia RVT y comprobar las mejoras mediante el auditor 08.

**User:** BIM Coordinator / VDC Specialist / BIM Content Manager (caso de uso ilustrativo). El valor se medirá con resultados reproducibles, no con promesas de ahorro.

## 2. MVP scope and exclusions

Dry run por componente; crear binding faltante, filtros simples y View Templates compatibles (desde vistas semilla o transferencia probada), aplicar propiedades seleccionadas y filtros a templates cuando esté especificado; guardar copia y reauditar. No borrar ni reemplazar componentes existentes en conflicto, ni replicar Transfer Project Standards completo. No afirmar generación de RTE hasta validar ese flujo por separado.

**Advanced backlog (fuera de Definition of Done del MVP):** Schedules, estilos, unidades, mayor cobertura de filtros y templates; Automated Project Setup (niveles, plantas, sheets y Dynamo) como extensión opcional; RTE reutilizable cuando se pruebe.

## 3. Test environment and prerequisites

Preparar reference.rvt y target.rvt de 08, shared_parameters.txt de ejemplo y copia de destino independiente no workshared. Definir tres View Templates, dos filtros simples y un binding compartido. Confirmar qué propiedades de templates y reglas de filtros realmente soporta la API 2024. Crear variante de conflicto de nombre/GUID y una vista compatible por tipo.

El primer paso local es verificar versión y ruta del entorno, crear copias de prueba y registrar baseline esperado. Los fixtures CSV/JSON se pueden versionar; los archivos Revit y datos privados no. No avanzar a escritura sobre modelos de producción.

## 4. Repository layout and architecture

Estructura propuesta; adaptar al árbol existente sin alterar otros proyectos. Los nombres de módulos pueden prefijarse para evitar colisiones entre extensiones.

```text
09-template-standardizer/
  README.md
  src/TemplateStandardTools.extension/VDC.tab/Content Tools.panel/Revit Template Standardizer.pushbutton/
    script.py
  src/TemplateStandardTools.extension/lib/                 # módulos con prefijo único, evitar colisiones
  config/                        # reglas de ejemplo y schema
  examples/                      # CSV/JSON sintéticos sanitizados
  tests/                         # pure tests + manual_test_plan.md
  screenshots/                   # evidencias verificadas
  sample-models/                 # RFA/RVT locales, no versionados
  outputs/                       # archivos locales, no versionados
```

`planner.py` compara snapshot de 08 y estándar; construye orden de dependencias bindings → filtros → templates → asignación. `bindings_writer.py` usa ExternalDefinition y BindingMap.Insert con categorías válidas y grupo compatible; `filter_writer.py` usa ParameterFilterElement.Create con reglas soportadas y mapea IDs dentro del destino; `view_writer.py` usa View.CreateViewTemplate si la vista fuente soporta creación, o CopyElements únicamente tras prueba de compatibilidad. `executor.py` gestiona TransactionGroup con transacciones hijas, commit/rollback comprobados y verificación antes de Assimilate; si una operación esencial falla, revertir grupo. SaveAs después de cierre de transacciones, copia nueva; restaurar SharedParametersFilename. No tratar copia de elementos como transferencia universal ni aceptar automáticamente duplicados de tipos.

## 5. Input/output data contracts

Entrada `template_standard.json` de 08; `config/apply_policy.json`: conflict_policy=skip_or_abort (abort en dependencia esencial), output_folder, supported_properties, source_view_mapping. `standard_changes.csv`: run_id, document_key, component_kind, component_key, action, prerequisite, old_value, desired_value, status, error. `manifest.json` enlaza auditoría before/after, hashes y versión de reglas. Identificar objetivos por clave semántica y GUID; resolver IDs en cada documento. Segunda corrida debe producir cero cambios para componentes ya conformes.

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

### M01 — Dependency-aware dry run

- **Build:** Construir plan con ADD/SKIP/CONFLICT/UNSUPPORTED y orden de dependencias; mostrar preview.
- **Test:** Probar target conforme, incompleto y con conflicto crítico; cancelar.
- **Acceptance:** Plan coincide con 08; no writes ni dependencia sin resolver.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`09-m01-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p09): plan template standard changes`

### M02 — Project parameter bindings

- **Build:** Crear binding faltante con shared definition correcta; validar categorías y data type; restaurar ruta global.
- **Test:** Probar alta, GUID conflictivo, categoría incompatible y rollback inducido.
- **Acceptance:** Binding exacto o bloqueo explícito; sin duplicados.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`09-m02-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p09): create safe project parameter bindings`

### M03 — Filters and supported rules

- **Build:** Crear dos filtros simples con IDs del destino; validar categorías/reglas y verificar inventario.
- **Test:** Probar reglas válidas y una incompatible; inspeccionar Filters.
- **Acceptance:** Dos filtros conformes en caso positivo; error controlado en negativo.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`09-m03-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p09): create compatible view filters`

### M04 — View templates and assignments

- **Build:** Crear una plantilla desde vista compatible, ampliar a tres; establecer propiedades y asignar filtros definidos. Explorar CopyElements solo como alternativa comprobada.
- **Test:** Verificar tres templates, tipo de vista, propiedades y filtro; probar nombre existente incompatible.
- **Acceptance:** Templates verificables; no overwrite ni pérdida de estándares existentes.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`09-m04-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p09): build supported view template standards`

### M05 — Atomic apply and re-audit

- **Build:** Integrar TransactionGroup, confirmar plan, ejecutar dependencias y revalidar antes de asimilar; guardar y reabrir copia.
- **Test:** Inducir fallo después de una transacción hija; comprobar rollback del grupo. Ejecutar segunda vez sobre copia conforme.
- **Acceptance:** Sin cambios parciales en fallo esencial; segunda corrida sin cambios; reporte before/after conciliado.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`09-m05-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p09): apply and verify template standards`

### M06 — Acceptance and checkpoint 03

- **Build:** Ejecutar suite local y demo; documentar límites de propiedades, conflictos y RTE.
- **Test:** Benchmark manual con mismas configuraciones; comprobar hash y auditoría 08.
- **Acceptance:** Tres templates, dos filtros y binding verificados; README, video y paquete de demostración.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`09-m06-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `docs(p09): publish template standardization workflow`

## 7. Test matrix

| ID | Scenario | Expected outcome | Actual status |
|---|---|---|---|
| P09-T01 | Plan con dependencias ausentes | Orden correcto o bloqueo antes de escribir | NOT RUN |
| P09-T02 | GUID existente con definición incompatible | Conflicto sin sustitución | NOT RUN |
| P09-T03 | Filtro con categoría no soportada | No creación incorrecta | NOT RUN |
| P09-T04 | Tres templates y dos filtros | Propiedades objetivo correctas según 08 | NOT RUN |
| P09-T05 | Fallo inducido tras transacción hija | Rollback del grupo comprobado | NOT RUN |
| P09-T06 | SaveAs falla o destino existe | No overwrite; estado SAVE_FAILED | NOT RUN |
| P09-T07 | Repetición sobre copia y nombre conflictivo | Cero cambios en conforme; conflicto visible | NOT RUN |
| P09-T08 | Reapertura, hash y before/after | Copia verificada; fuente intacta | NOT RUN |

Para cada prueba registrar: fecha, entorno, SHA, fixture y versión de esquema, pasos, expected, actual, PASS/FAIL/NOT RUN, evidencia y issue asociado. Para fallos inducidos, documentar mecanismo de prueba que no llegue a código de producción. Para writes comprobar originales y copias independientemente; no confundir rollback transaccional con recuperar archivos guardados.

## 8. Metrics and portfolio evidence

Componentes aplicados/verificados; reglas corregidas y pendientes; tiempo de configuración y revisión; cobertura de propiedades explícitamente soportadas.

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

Checkpoint 03 con 08+09; 10 puede cargar contenido aprobado a proyectos estandarizados; 11 consume auditorías before/after. Project setup queda opcional y no cambia numeración.

**Transfer template:** project/status; branch & SHA; actual paths; installed environment; implemented features; tests executed + evidence; limitations; API lessons; exported schemas + fixture location; next-project dependencies; decisions pending.

## 11. Technical references and learning agenda

- https://help.autodesk.com/cloudhelp/2024/ENU/Revit-API/files/Revit_API_Developers_Guide/Basic_Interaction_with_Revit_Elements/Views/Revit_API_Revit_API_Developers_Guide_Basic_Interaction_with_Revit_Elements_Views_View_Filters_html.html
- https://help.autodesk.com/cloudhelp/2024/PTB/Revit-API/files/Revit_API_Developers_Guide/Basic_Interaction_with_Revit_Elements/Views/Revit_API_Revit_API_Developers_Guide_Basic_Interaction_with_Revit_Elements_Views_View_Templates_html.html
- https://docs.pyrevitlabs.io/ (cuando aplique)

Consultar documentación de la versión 2024 y confirmar firmas en Revit local; las referencias no garantizan compatibilidad de todos los overloads. Después de cada milestone, explicar el flujo, revisar clases utilizadas, justificar decisiones de seguridad y anotar una lección que puedas explicar en entrevista.

## 12. Starter prompts

### ChatGPT — dedicated project

> Iniciemos **Project 09 — Revit Template Standardizer**. Usa este plan, el roadmap maestro v4 y el contexto histórico del portafolio. Los proyectos 01–04 ya fueron desarrollados según mi actualización. Revisa el repo y la carpeta propuesta antes de afirmar su estado. Entorno: Revit 2024.3 (interfaz española), pyRevit 7.1, IronPython, Windows, VS Code, Git/GitHub. Empieza por M01; diferencia código implementado de pruebas reales. Explica en español; código, comentarios, UI y README en inglés. Trabaja con bloques completos y milestones comprobables. No modifiques otros proyectos ni publiques cambios sin mi autorización. Al finalizar, prepara el handoff y el checkpoint que corresponda.

### Codex Cloud — implementation task

> Implement Project 09 — Revit Template Standardizer from this plan on its dedicated branch. Inspect the actual repository baseline; edit only `09-template-standardizer/`. Do not change shared/root files, merge, or claim Revit/Power BI runtime validation. Follow the specified contracts and milestone commits; use synthetic fixtures if upstream projects are not ready. Run available pure/static tests and report exact commands, outputs, limitations and remaining Windows/Revit or BI acceptance steps. Preserve existing source files and use safe transaction/file policies. Provide a concise handoff for local validation. Do not embed private portfolio context or employer communications in repository files.
