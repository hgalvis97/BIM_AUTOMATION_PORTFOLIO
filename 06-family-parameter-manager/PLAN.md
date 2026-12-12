# Project 06 — Batch Family Parameter Manager

**Development Plan v4.0** | 2026-12-11 | **Status: PLANNED**
**Branch propuesta:** `feature/06-family-parameter-manager`
**Entorno:** Revit 2024.3 (interfaz española), pyRevit 7.1, IronPython, Windows, VS Code, Git/GitHub.

> Este es un plan de implementación y aprendizaje, no un registro de funcionalidades ejecutadas. Las reglas, fixtures y nombres de carpeta son propuestas; validar el repositorio y los overloads de API al iniciar.

## 1. Business case and objective

Corregir parámetros corporativos en muchas familias es repetitivo, propenso a errores y puede introducir definiciones incompatibles.

**Goal:** Agregar o actualizar un shared parameter de texto de tipo en un lote de RFA, con preview, copias, transacciones y reauditoría.

**User:** BIM Coordinator / VDC Specialist / BIM Content Manager (caso de uso ilustrativo). El valor se medirá con resultados reproducibles, no con promesas de ahorro.

## 2. MVP scope and exclusions

MVP: shared parameter Text de tipo `Portfolio_ContentCode`; preflight por archivo, preview ADD/SET/SKIP/CONFLICT, confirmación y transacción por documento. Asignar valor por tipo mediante FamilyManager.CurrentType/Set; guardar en carpeta independiente y volver a abrir para verificar. No tocar fórmulas, geometría ni parámetros de instancia; no reemplazar definiciones con mismo nombre y distinto GUID, ni modificar archivos de origen. Un fallo de una familia no revierte otras copias guardadas.

**Advanced backlog (fuera de Definition of Done del MVP):** Reemplazo controlado de parámetros, valores numéricos con unidades, reglas por categoría, múltiples parámetros y políticas de migración de fórmulas; solo tras validar dependencias.

## 3. Test environment and prerequisites

Preparar cinco RFA de prueba con tipos existentes, un shared_parameters.txt de muestra creado con Revit y GUID fijo, JSON de reglas de 05 y carpeta de salida vacía. Incluir un RFA con GUID en conflicto; mantenerlo como fixture negativo adicional, no como uno de los cinco casos exitosos. Capturar valores originales y hash. Si 05 aún no está validado, usar su contrato y fixtures sintéticos; la integración real se valida posteriormente.

El primer paso local es verificar versión y ruta del entorno, crear copias de prueba y registrar baseline esperado. Los fixtures CSV/JSON se pueden versionar; los archivos Revit y datos privados no. No avanzar a escritura sobre modelos de producción.

## 4. Repository layout and architecture

Estructura propuesta; adaptar al árbol existente sin alterar otros proyectos. Los nombres de módulos pueden prefijarse para evitar colisiones entre extensiones.

```text
06-family-parameter-manager/
  README.md
  src/FamilyParameterTools.extension/VDC.tab/Content Tools.panel/Batch Family Parameter Manager.pushbutton/
    script.py
  src/FamilyParameterTools.extension/lib/                 # módulos con prefijo único, evitar colisiones
  config/                        # reglas de ejemplo y schema
  examples/                      # CSV/JSON sintéticos sanitizados
  tests/                         # pure tests + manual_test_plan.md
  screenshots/                   # evidencias verificadas
  sample-models/                 # RFA/RVT locales, no versionados
  outputs/                       # archivos locales, no versionados
```

`change_plan.py` genera plan sin escribir; `shared_parameters.py` resuelve ExternalDefinition por GUID y restaura Application.SharedParametersFilename en finally; `family_writer.py` maneja ciclo documento/Transaction/SaveAs; `verification.py` reabre copia; `reporting.py` registra estados. Usar AddParameter(ExternalDefinition, ForgeTypeId, bool) de Revit 2024 con grupo compatible y isInstance=False; no asumir valor asignable sin CurrentType. Tras Commit comprobar status; si excepción durante transacción activa, RollBack y verificar. Guardar únicamente después de commit; fallo de SaveAs = no publicado; cerrar sin guardar origen. No sobrescribir salida, usar carpeta por run y revalidar cambios respecto al origen antes de aplicar preview.

## 5. Input/output data contracts

`config/change_rules.json`: schema_version, standard_version, parameter_name, shared_guid, binding=type, data_type=text, default_value o tabla de overrides por relative_path/type_name, conflict_policy=skip. `change_plan.csv`: run_id, file_id, source_hash, type_key, parameter_key, operation, old_value, new_value, reason. `changes.csv`: plan_id, status (COMMITTED_SAVED_VERIFIED / NO_CHANGE / CONFLICT / ROLLED_BACK / SAVE_FAILED / VERIFY_FAILED / CANCELLED / ERROR), output_relative_path, transaction_status, error. Exportar manifest y resultados de reauditoría 05 como nueva corrida; registrar vínculo de origen/copia. Si el origen cambia después de preview, invalidar plan.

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

### M01 — Change contract and dry run

- **Build:** Resolver reglas y GUID, inventariar destino, calcular cambios sin Transactions. Definir conflictos de nombre, tipo y binding; incluir confirmación explícita.
- **Test:** Probar ADD, SET, SKIP y CONFLICT con familias preparadas; cancelar.
- **Acceptance:** Preview explica cada operación; no modifica ni guarda; GUID erróneo bloqueado.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`06-m01-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p06): plan shared parameter changes`

### M02 — Single-family parameter addition

- **Build:** Resolver ExternalDefinition; agregar a un documento de prueba con Transaction y grupo compatible; restaurar ruta shared parameters.
- **Test:** Agregar a una familia; inducir excepción tras AddParameter y verificar rollback en documento.
- **Acceptance:** Parámetro correcto por GUID/binding; en fallo no queda agregado; ruta global restaurada.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`06-m02-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p06): add shared parameter transactionally`

### M03 — Type value updates and safe save

- **Build:** Seleccionar cada CurrentType, validar escribibilidad, aplicar valores; guardar copia sin sobrescribir. Reabrir y comprobar GUID y valores.
- **Test:** Dos tipos con valores distintos; destino existente y parámetro con fórmula o sin tipo.
- **Acceptance:** Copias verificadas; originales intactos; conflicto explícito; estado SaveAs no confundido con commit.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`06-m03-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p06): update family types and save verified copies`

### M04 — Batch execution and recovery

- **Build:** Ejecutar plan confirmado por archivo; registrar resultado terminal, tiempos y errores; cancelar entre archivos; implementar segunda corrida no destructiva.
- **Test:** Lote de cinco válidos más un conflicto; fallo inducido después de un éxito; repetir sobre copias.
- **Acceptance:** Cinco copias válidas en corrida positiva, conflictos aislados, segunda corrida no genera cambios de parámetros.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`06-m04-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p06): process family batches with recovery logs`

### M05 — Re-audit integration

- **Build:** Consumir salida 05 o ejecutarla localmente sobre copias, comparar misma regla/target con baseline; reconciliar fallos no corregidos.
- **Test:** Auditar antes y después; incluir un conflicto que siga abierto.
- **Acceptance:** Reducción real de hallazgos objetivo; no se declaran corregidas reglas no evaluadas.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`06-m05-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p06): reconcile before and after audits`

### M06 — Acceptance and checkpoint 01

- **Build:** Ejecutar suite, hashes y pruebas de restauración; documentar resultado, video audit→fix→audit y resumen ejecutivo.
- **Test:** Comparar cinco archivos con flujo manual equivalente; confirmar evidencias críticas en Revit.
- **Acceptance:** README, reporte, commits y demo listos; las observaciones de la demo pueden orientar el alcance de 07.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`06-m06-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `docs(p06): publish family standardization evidence`

## 7. Test matrix

| ID | Scenario | Expected outcome | Actual status |
|---|---|---|---|
| P06-T01 | Parámetro ausente | ADD, GUID y tipo correctos | NOT RUN |
| P06-T02 | Ya existe y valor idéntico | NO_CHANGE | NOT RUN |
| P06-T03 | GUID distinto o binding incompatible | CONFLICT; sin modificación | NOT RUN |
| P06-T04 | Dos tipos, fórmula o sin CurrentType | Valores correctos o skip explícito | NOT RUN |
| P06-T05 | Excepción inducida después de escribir | Rollback comprobado; ruta global restaurada | NOT RUN |
| P06-T06 | Destino existe o SaveAs falla | No sobrescribe; estado correcto | NOT RUN |
| P06-T07 | Lote con fallo parcial y cancelación | Resultados independientes, originales intactos | NOT RUN |
| P06-T08 | Repetición y reauditoría | Sin cambios adicionales; hallazgos reconciliados | NOT RUN |

Para cada prueba registrar: fecha, entorno, SHA, fixture y versión de esquema, pasos, expected, actual, PASS/FAIL/NOT RUN, evidencia y issue asociado. Para fallos inducidos, documentar mecanismo de prueba que no llegue a código de producción. Para writes comprobar originales y copias independientemente; no confundir rollback transaccional con recuperar archivos guardados.

## 8. Metrics and portfolio evidence

Familias y tipos modificados/verificados; conflictos; reglas objetivo corregidas; porcentaje de cumplimiento con denominador explícito; tiempo total y por familia.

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

Checkpoint 01 con 05+06. Entregar a 07 ejemplos de shared parameter, política de copia y contratos; 10/11 consumen provenance y logs. Usar códigos de prueba sintéticos en la evidencia pública.

**Transfer template:** project/status; branch & SHA; actual paths; installed environment; implemented features; tests executed + evidence; limitations; API lessons; exported schemas + fixture location; next-project dependencies; decisions pending.

## 11. Technical references and learning agenda

- https://www.revitapidocs.com/2024/bff507b1-caa3-bf4c-f7f1-c56cade391f8.htm
- https://help.autodesk.com/cloudhelp/2024/PTB/Revit-API/files/Revit_API_Developers_Guide/Revit_Geometric_Elements/Family_Documents/Revit_API_Revit_API_Developers_Guide_Revit_Geometric_Elements_Family_Documents_Managing_family_types_and_parameters_html.html
- https://docs.pyrevitlabs.io/ (cuando aplique)

Consultar documentación de la versión 2024 y confirmar firmas en Revit local; las referencias no garantizan compatibilidad de todos los overloads. Después de cada milestone, explicar el flujo, revisar clases utilizadas, justificar decisiones de seguridad y anotar una lección que puedas explicar en entrevista.

## 12. Starter prompts

### ChatGPT — dedicated project

> Iniciemos **Project 06 — Batch Family Parameter Manager**. Usa este plan, el roadmap maestro v4 y el contexto histórico del portafolio. Los proyectos 01–04 ya fueron desarrollados según mi actualización. Revisa el repo y la carpeta propuesta antes de afirmar su estado. Entorno: Revit 2024.3 (interfaz española), pyRevit 7.1, IronPython, Windows, VS Code, Git/GitHub. Empieza por M01; diferencia código implementado de pruebas reales. Explica en español; código, comentarios, UI y README en inglés. Trabaja con bloques completos y milestones comprobables. No modifiques otros proyectos ni publiques cambios sin mi autorización. Al finalizar, prepara el handoff y el checkpoint que corresponda.

### Codex Cloud — implementation task

> Implement Project 06 — Batch Family Parameter Manager from this plan on its dedicated branch. Inspect the actual repository baseline; edit only `06-family-parameter-manager/`. Do not change shared/root files, merge, or claim Revit/Power BI runtime validation. Follow the specified contracts and milestone commits; use synthetic fixtures if upstream projects are not ready. Run available pure/static tests and report exact commands, outputs, limitations and remaining Windows/Revit or BI acceptance steps. Preserve existing source files and use safe transaction/file policies. Provide a concise handoff for local validation. Do not embed private portfolio context or employer communications in repository files.
