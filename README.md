# BIM Automation Portfolio

### Python | Autodesk Revit API | pyRevit | Digital Construction

A collection of practical BIM automation projects focused on improving model data quality, reducing repetitive tasks, and connecting Building Information Modeling (BIM) with software development and data-driven construction workflows.

This portfolio documents the development of automation tools using Python, the Autodesk Revit API, and pyRevit.

**Focus Areas:** BIM Automation · VDC · AEC Technology · Data Analytics · Construction Technology

---

## Projects

### 01 — BIM Model QA Checker

**Status: Functional Prototype — Tested in Revit 2024**

A custom pyRevit tool that analyzes door elements, extracts BIM parameters, identifies data quality issues, and generates an interactive quality assurance report.

![BIM QA Checker — Duplicate Mark Detection](01-bim-model-qa/screenshots/14-duplicate-mark-detection.png)

**Key Features**

- Automated collection of door instances using `FilteredElementCollector`.
- Extraction of instance and type parameters.
- Conversion of dimensional values to millimeters.
- Detection of missing Marks, duplicate Marks, missing dimensions, and invalid dimensions.
- Interactive QA reports with element navigation links.
- Read-only model analysis.

**Technologies:** Python, IronPython, pyRevit, Autodesk Revit API

**Verified Results**

- 16 door instances analyzed in an Autodesk sample model.
- 5 distinct door types identified.
- Missing Mark detection tested through controlled model changes.
- Duplicate Mark detection verified using two doors sharing Mark `206A`.

[View Project Documentation](01-bim-model-qa/README.md) | [Explore Source Code](01-bim-model-qa/src/VDCTools.extension/VDC.tab/Quality%20Control.panel/Model%20QA.pushbutton/script.py)

---

### 02 — Batch Parameter Editor

**Status: Functional Prototype — Published and Partially Verified in Revit 2024.3**

A custom pyRevit tool that enables controlled editing of instance text parameters across selected Revit elements.

Unlike Project 01, which focuses on read-only model analysis, this project introduces model modifications through Revit API transactions.

![Batch Parameter Editor — Successful Update](02-batch-parameter-editor/screenshots/01-successful-batch-update.png)

**Key Features**

- Instance selection using the Revit API.
- Batch editing of built-in `Comments`.
- Single-element editing of `Mark`.
- Automatic discovery of compatible instance text parameters.
- Parameter validation based on availability, storage type, and editability.
- Change preview and user confirmation.
- Atomic updates using `DB.Transaction`.
- Rollback handling and execution reports.

**Technologies:** Python, IronPython, pyRevit 7.1, Autodesk Revit 2024.3 API

**Verified Results**

- Successfully updated 3 door instances.
- Applied `QA TEST` to the Comments parameter.
- Transaction committed successfully.
- Verified updated values in Revit Properties.
- Automatic parameter selection interface loaded with 2 selected doors.

**Validation Notes**

- Automatic discovery of custom parameters is implemented but has not received a complete controlled write test.
- Transaction rollback handling is implemented; full test evidence remains pending.
- Workshared model scenarios have not been validated.

[View Project Documentation](02-batch-parameter-editor/README.md) | [Explore Source Code](02-batch-parameter-editor/src/BatchParameterTools.extension/VDC.tab/Parameter%20Tools.panel/Batch%20Editor.pushbutton/script.py)

---

### 03 — BIM Quantity Extractor

**Status: Planned — Next Project**

A BIM data extraction tool designed to collect model quantities, group elements by category, family, and type, and prepare structured datasets for external analysis.

**Planned Features**

- Element collection using the Revit API.
- Quantity extraction from supported model categories.
- Family and type grouping.
- Quantity aggregation.
- Structured CSV export.
- Data preparation for Excel and Power BI workflows.

**Technologies:** Python, pyRevit, Autodesk Revit API, CSV, Data Analytics

---

## Technology Stack

| Technology | Application |
|---|---|
| Python | Automation logic and data processing |
| Autodesk Revit API | Accessing and modifying BIM model data |
| pyRevit | Custom Revit extensions and interfaces |
| IronPython | Scripting within pyRevit |
| Autodesk Revit 2024.3 | BIM development and testing |
| Visual Studio Code | Code development |
| Git & GitHub | Version control and documentation |

## Development Approach

Each project follows an iterative workflow:

1. **Problem Identification** — Define a practical BIM workflow problem.
2. **API Exploration** — Identify relevant Revit classes, elements, and parameters.
3. **Development** — Implement a functional automation tool.
4. **Validation** — Test against controlled Revit sample models.
5. **Version Control** — Commit meaningful development milestones.
6. **Documentation** — Record features, results, limitations, and future improvements.
7. **Technical Review** — Review the Python concepts and Revit API decisions.

The objective is to build practical solutions while developing a deeper understanding of BIM data structures and software engineering.

## Repository Structure

This repository is the complete portfolio. Each numbered folder is a separate project; development continues on a dedicated branch for each project.

| Project | Documentation | Current scope |
|---|---|---|
| 01 — BIM Model QA Checker | [README](01-bim-model-qa/README.md) | See project validation evidence |
| 02 — Batch Parameter Editor | [README](02-batch-parameter-editor/README.md) | See project validation evidence |
| 03 — BIM Quantity Extractor | [README](03-bim-quantity-extractor/README.md) | See project validation evidence |
| 04 — BIM Smart QA | [README](04-bim-smart-qa/README.md) | See project validation evidence |
| 05 — Family Library Auditor | [README](05-family-library-auditor/README.md) | Read-only Revit 2024 family audits, configurable BIM checks and CSV/JSON exports. Six fixture outcomes verified. |
| 06 — Family Parameter Manager | [README](06-family-parameter-manager/README.md) | Shared Text Type parameter updates with preview, independent copies and reopen verification. Five families / 29 type values verified; documented limits. |
| 07 — Parametric Family Generator | [Plan](07-parametric-family-generator/PLAN.md) | Planned |
| 08 — Template Standards Auditor | [Plan](08-template-standards-auditor/PLAN.md) | Planned |
| 09 — Template Standardizer | [Plan](09-template-standardizer/PLAN.md) | Planned |
| 10 — Content Library Manager | [Plan](10-content-library-manager/PLAN.md) | Planned |
| 11 — BIM Data Pipeline | [Plan](11-bim-data-pipeline/PLAN.md) | Planned |

Code, configuration, technical plans, documentation and evidence are versioned. Local Revit models, backups, generated outputs and private context plans are excluded through `.gitignore`; project folders themselves are included.

## Professional Interests

My interests lie at the intersection of civil engineering, construction operations, programming, and data analytics.

I am particularly interested in applying automation and digital technologies to improve BIM coordination, construction productivity, information management, and decision-making in the Architecture, Engineering, and Construction (AEC) industry.

This portfolio represents practical, hands-on learning and the progressive development of technical skills in BIM Automation, VDC, and Digital Construction.

## References

- [Autodesk Revit API Documentation](https://www.revitapidocs.com/2024/)
- [Autodesk Revit API Developer Guide](https://help.autodesk.com/cloudhelp/2024/ENU/Revit-API/files/Revit_API_Developers_Guide/Revit_API_Revit_API_Developers_Guide_html.html)
- [pyRevit Documentation](https://docs.pyrevitlabs.io/)
- [pyRevit GitHub Repository](https://github.com/pyrevitlabs/pyRevit)

---

**BIM Automation Portfolio**

*From construction experience to practical digital solutions.*
