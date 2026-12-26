# RepoSentry AI Management System

The documents that make up the AI management system (AIMS) for RepoSentry, a web service that scans software repositories for security risks. The system is aligned to ISO/IEC 42001. It is not certified.

This is work in progress. Each document stays at Draft until its owner approves it.

## This repository is public

It never contains secrets, keys, passwords, server details, personal data or descriptions of security weaknesses. Those are kept privately.

## How it works

- Each document is a Markdown file in `docs/`. The Markdown is the master copy.
- `build.py` turns a document into a branded PDF in `out/`, which is not stored in git.
- The build stops if a document's control block is incomplete. It also refuses to build a document marked Approved while anything is still waiting to be confirmed.
- Every change is made through a pull request that says what changed and why. This gives a record of versions and approvals.

## Documents

The numbering is our own. The standard does not require it.

| ID | Document | Status |
| --- | --- | --- |
| AIMS-01 | AI Management System Scope | Draft |
| AIMS-02 | AI System Inventory | Planned |
| AIMS-03 | AI Policy | Planned |
| AIMS-04 | Roles and Responsibilities | Planned |
| AIMS-05 | AI Risk Assessment Method | Planned |
| AIMS-06 | AI Risk Register and Treatment Plan | Kept privately |
| AIMS-07 | AI System Impact Assessment | Planned |
| AIMS-08 | Legal and Regulatory Register | Planned |
| AIMS-09 | Statement of Applicability | Planned |
| AIMS-10 | AI Objectives and Monitoring Plan | Planned |
| AIMS-11 | AI Incident and Change Procedure | Planned |
| AIMS-12 | Internal Audit and Management Review | Planned |

## Build a PDF

Needs Python 3 and WeasyPrint.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install markdown pyyaml
python build.py docs/AIMS-01-scope.md
```

## Fonts

IBM Plex Sans and IBM Plex Mono, used under the SIL Open Font License. The licences are in `brand/fonts/`.

## Owner

Shaid Hussain
