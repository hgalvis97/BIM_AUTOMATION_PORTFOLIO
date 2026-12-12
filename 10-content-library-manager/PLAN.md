# Project 10 — BIM Content Library Manager

**Development Plan v4.0** | 2026-12-11 | **Status: PLANNED**
**Branch propuesta:** `feature/10-content-library-manager`
**Entorno:** Revit 2024.3 (interfaz española), pyRevit 7.1, IronPython, Windows, VS Code, Git/GitHub.

> Este es un plan de implementación y aprendizaje, no un registro de funcionalidades ejecutadas. Las reglas, fixtures y nombres de carpeta son propuestas; validar el repositorio y los overloads de API al iniciar.

## 1. Business case and objective

Encontrar contenido correcto entre carpetas dispersas y revisiones distintas ralentiza el modelado y facilita el uso de familias desactualizadas.

**Goal:** Indexar familias auditadas, mostrar metadata y versiones, buscar contenido aprobado y cargar una familia de forma controlada en Revit.

**User:** BIM Coordinator / VDC Specialist / BIM Content Manager (caso de uso ilustrativo). El valor se medirá con resultados reproducibles, no con promesas de ahorro.

## 2. MVP scope and exclusions

Importar inventario, validar schema, resolver rutas relativas a una biblioteca seleccionada, buscar por nombre/categoría/código, mostrar versión/hash y estado de auditoría/aprobación. Detectar potenciales duplicados por hash sin borrar; confirmar selección y cargar solo contenido aprobado, vigente y compatible. No sobrescribir familias ya cargadas ni implementar permisos multiusuario en MVP.

**Advanced backlog (fuera de Definition of Done del MVP):** Thumbnails, WPF avanzado, comparación de revisiones, sincronización, catálogos por tipo, almacenamiento centralizado y gobernanza multiusuario.

## 3. Test environment and prerequisites

Usar inventario de 05 y copias de 06/07 cuando estén verificadas, o fixture sintético mientras se desarrolla. Preparar 10–15 registros con archivos locales válidos, faltantes, dos hashes iguales y una nueva revisión. Crear lista de aprobación de ejemplo revisada manualmente, separada del resultado de auditoría. Preparar RVT vacío y otro con familia del mismo nombre.

El primer paso local es verificar versión y ruta del entorno, crear copias de prueba y registrar baseline esperado. Los fixtures CSV/JSON se pueden versionar; los archivos Revit y datos privados no. No avanzar a escritura sobre modelos de producción.

## 4. Repository layout and architecture

Estructura propuesta; adaptar al árbol existente sin alterar otros proyectos. Los nombres de módulos pueden prefijarse para evitar colisiones entre extensiones.

```text
10-content-library-manager/
  README.md
  src/ContentLibraryTools.extension/VDC.tab/Content Tools.panel/BIM Content Library Manager.pushbutton/
    script.py
  src/ContentLibraryTools.extension/lib/                 # módulos con prefijo único, evitar colisiones
  config/                        # reglas de ejemplo y schema
  examples/                      # CSV/JSON sintéticos sanitizados
  tests/                         # pure tests + manual_test_plan.md
  screenshots/                   # evidencias verificadas
  sample-models/                 # RFA/RVT locales, no versionados
  outputs/                       # archivos locales, no versionados
```

`index.py` importa inventario y metadata de aprobación; `search.py` filtra DTOs sin Revit; `path_guard.py` resuelve rutas dentro de root y verifica hash; `ui.py` usa pyRevit forms; `loader.py` inspecciona familias cargadas, confirma y llama a LoadFamily desde archivo con transacción adecuada al overload validado. `report.py` registra load attempts. Para evitar reemplazo silencioso, prevalidar identidad/nombre y bloquear conflicto; no confiar en nombre de archivo como nombre interno. Usar política conservadora ante identidad desconocida. Aprobación humana no es equivalente a PASS técnico.

## 5. Input/output data contracts

Entrada `families.csv`, `family_types.csv`, `manifest.json` de 05; `approvals.csv`: library_id, file_id, content_hash, revision_label, approval_status, approved_by_demo_role, approval_date, comment. `library_index.csv`: file_id, content_hash, relative_path, internal_family_name (del inventario 05; si falta, bloquear carga hasta resolverlo), category_key, type_count, revision_label, audit_status, approval_status, availability_status. `load_events.csv`: event_id, event_time_utc, file_id, content_hash, target_document_key, status, reason. Cambiar hash invalida aprobación anterior; revisión textual no se infiere automáticamente. Sin rutas absolutas en export público.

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

### M01 — Library index and identity

- **Build:** Importar CSV/manifest, validar claves y normalizar rutas; definir aprobación independiente y fixtures.
- **Test:** Registros duplicados, esquema erróneo y dos revisiones de un file_id.
- **Acceptance:** Índice reproduce fuentes, distingue revisión y aprobación; sin pérdida silenciosa.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`10-m01-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p10): build versioned content index`

### M02 — Search and filters

- **Build:** Implementar búsqueda por nombre/categoría/código y filtros de aprobación; interfaz pyRevit simple.
- **Test:** Consultas con mayúsculas, acentos, cero resultados y cancelación.
- **Acceptance:** Resultados coinciden con matriz esperada; no escribe modelo.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`10-m02-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p10): search and filter family content`

### M03 — Availability and stale content checks

- **Build:** Comprobar existencia, contención de rutas y hash antes de permitir carga; identificar duplicados exactos.
- **Test:** Ruta faltante, path traversal, hash cambiado, duplicado por contenido.
- **Acceptance:** Bloqueo de archivo no válido; posibles duplicados reportados sin borrado.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`10-m03-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p10): validate content revisions and availability`

### M04 — Controlled family loading

- **Build:** Consultar Family/FamilySymbol cargados; confirmar carga y utilizar overload desde RFA con política no overwrite; registrar resultado.
- **Test:** Familia aprobada y no aprobada, conflicto de nombre interno, cancelación y fallo inducido.
- **Acceptance:** Carga exitosa solo en caso válido; no altera familia existente; rollback comprobado si aplica.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`10-m04-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p10): load approved content safely`

### M05 — Audit trail and end-to-end demo

- **Build:** Exportar índice y eventos con claves compatibles con 11; mostrar flujo buscar→verificar→cargar.
- **Test:** Cargar desde biblioteca actualizada, repetir y conciliar logs.
- **Acceptance:** Cada intento tiene estado; hash y aprobación se mantienen trazables.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`10-m05-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `feat(p10): export library and loading events`

### M06 — Acceptance and publication

- **Build:** Ejecutar suite, medir búsqueda/carga frente a explorador y documentar gobernanza limitada.
- **Test:** Pruebas locales con usuarios simulados y RVT desechable.
- **Acceptance:** README, screenshot de búsqueda y evidencia de carga; fixture para 11.
- **Evidence:** `tests/manual_test_plan.md` o log de pure tests, resultado esperado/real, captura si aplica (`10-m06-*.png`), SHA y estado del milestone. No registrar PASS sin ejecutar.
- **Commit propuesto:** `docs(p10): publish BIM content library workflow`

## 7. Test matrix

| ID | Scenario | Expected outcome | Actual status |
|---|---|---|---|
| P10-T01 | Índice válido y esquema incompatible | Carga de índice o rechazo explícito | NOT RUN |
| P10-T02 | Búsqueda y filtro sin resultados | Coincidencias exactas según fixture | NOT RUN |
| P10-T03 | RFA faltante o ruta fuera de root | Bloqueo | NOT RUN |
| P10-T04 | Hash cambiado / duplicados exactos | Aprobación invalidada; duplicado reportado | NOT RUN |
| P10-T05 | Familia no aprobada | No carga | NOT RUN |
| P10-T06 | Familia aprobada y no cargada | Family y tipos verificados en Revit | NOT RUN |
| P10-T07 | Familia existente/cancelación/fallo | Sin overwrite ni cambio no confirmado | NOT RUN |
| P10-T08 | Logs y segunda corrida | Trazabilidad y estado consistente | NOT RUN |

Para cada prueba registrar: fecha, entorno, SHA, fixture y versión de esquema, pasos, expected, actual, PASS/FAIL/NOT RUN, evidencia y issue asociado. Para fallos inducidos, documentar mecanismo de prueba que no llegue a código de producción. Para writes comprobar originales y copias independientemente; no confundir rollback transaccional con recuperar archivos guardados.

## 8. Metrics and portfolio evidence

Tiempo de búsqueda y carga completa; precisión de resultados; contenido aprobado y disponible; intentos bloqueados correctamente; no inventar ahorro sin medir.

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

11 recibe índice, registros de revisión/aprobación y load_events. Mantener distinción entre auditoría técnica y aprobación. Checkpoint 04 se realiza con 10+11.

**Transfer template:** project/status; branch & SHA; actual paths; installed environment; implemented features; tests executed + evidence; limitations; API lessons; exported schemas + fixture location; next-project dependencies; decisions pending.

## 11. Technical references and learning agenda

- https://www.revitapidocs.com/2024/
- https://docs.pyrevitlabs.io/
- https://docs.pyrevitlabs.io/ (cuando aplique)

Consultar documentación de la versión 2024 y confirmar firmas en Revit local; las referencias no garantizan compatibilidad de todos los overloads. Después de cada milestone, explicar el flujo, revisar clases utilizadas, justificar decisiones de seguridad y anotar una lección que puedas explicar en entrevista.

## 12. Starter prompts

### ChatGPT — dedicated project

> Iniciemos **Project 10 — BIM Content Library Manager**. Usa este plan, el roadmap maestro v4 y el contexto histórico del portafolio. Los proyectos 01–04 ya fueron desarrollados según mi actualización. Revisa el repo y la carpeta propuesta antes de afirmar su estado. Entorno: Revit 2024.3 (interfaz española), pyRevit 7.1, IronPython, Windows, VS Code, Git/GitHub. Empieza por M01; diferencia código implementado de pruebas reales. Explica en español; código, comentarios, UI y README en inglés. Trabaja con bloques completos y milestones comprobables. No modifiques otros proyectos ni publiques cambios sin mi autorización. Al finalizar, prepara el handoff y el checkpoint que corresponda.

### Codex Cloud — implementation task

> Implement Project 10 — BIM Content Library Manager from this plan on its dedicated branch. Inspect the actual repository baseline; edit only `10-content-library-manager/`. Do not change shared/root files, merge, or claim Revit/Power BI runtime validation. Follow the specified contracts and milestone commits; use synthetic fixtures if upstream projects are not ready. Run available pure/static tests and report exact commands, outputs, limitations and remaining Windows/Revit or BI acceptance steps. Preserve existing source files and use safe transaction/file policies. Provide a concise handoff for local validation. Do not embed private portfolio context or employer communications in repository files.
