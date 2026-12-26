# RepoSentry AI Management System

The documents that make up the AI management system (AIMS) for RepoSentry, a web service that scans software repositories for security risks. The system is aligned to ISO/IEC 42001. It is not certified.

This is work in progress. Each document stays at Draft until its owner approves it.

## This repository is public

It never contains secrets, keys, passwords, server details, personal data or descriptions of security weaknesses. Those are kept privately.

## How it works

- Each document is written in Word. The Word master is kept offline and never stored here.
- `build.py` turns a Word master into a branded PDF. Only PDFs are published.
- Each finished document is filed as a PDF in `evidence/`, in the folder for the clause or control it answers. For example, clause 4 documents are in `evidence/clauses/4_context_of_the_organisation/`.
- The build stops if a document's control table is incomplete. It also refuses to build a document marked Approved while anything is still waiting to be confirmed.
- Every change is made through a pull request that says what changed and why. This gives a record of versions and approvals.

## Documents

Each document is named after the ISO/IEC 42001 clause it answers, for example `AIMS_4.3`.

| ID | Document | Status |
| --- | --- | --- |
| AIMS_4.1 | Understanding the organisation and its context | Draft |
| AIMS_4.2 | Understanding the needs and expectations of interested parties | Draft |
| AIMS_4.3 | Determining the scope of the AI management system | Draft |
| AIMS_4.3a | AI system inventory | Planned |
| AIMS_5.2 | AI policy | Planned |
| AIMS_5.3 | Roles, responsibilities and authorities | Planned |
| AIMS_6.1.2 | AI risk assessment method | Planned |
| AIMS_6.1.3 | Statement of Applicability | Planned |
| AIMS_6.1.4 | AI system impact assessment | Planned |
| AIMS_6.2 | AI objectives | Planned |
| AIMS_8.2 | AI risk register and treatment plan | Kept privately |
| AIMS_9.1 | Monitoring and measuring | Planned |
| AIMS_9.2 | Internal audit programme | Planned |
| AIMS_9.3 | Management review | Planned |
| AIMS_10.2 | Incident, nonconformity and change procedure | Planned |

## Build a PDF

Needs Python 3 and WeasyPrint.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install markdown pyyaml python-docx
python build.py path/to/AIMS_4.3_Determining_the_scope_of_the_AI_management_system.docx
```

## Fonts

IBM Plex Sans and IBM Plex Mono, used under the SIL Open Font License. The licences are in `brand/fonts/`.

## Owner

Shaid Hussain
