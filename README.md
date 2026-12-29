<p align="center">
  <img src="assets/reposentry-logo.svg" width="96" alt="RepoSentry logo">
</p>

<h1 align="center">RepoSentry AI Management System</h1>

RepoSentry checks whether a GitHub repository is safe to run locally and safe to contribute to. It uses AI to review code, detect prompt injection aimed at AI coding agents, and propose fixes.

This repository holds the AI management system (AIMS) that governs that AI. It is aligned to ISO/IEC 42001 and is a work in progress. It is not certified.

## Documents

One document per clause of ISO/IEC 42001. Each stays in Draft until the owner approves it.

| Clause | Document | Status |
| --- | --- | --- |
| 4.1 | [Understanding the organisation and its context](evidence/clauses/4_context_of_the_organisation/AIMS_4.1_Understanding_the_organisation_and_its_context.pdf) | Draft |
| 4.2 | [Understanding the needs and expectations of interested parties](evidence/clauses/4_context_of_the_organisation/AIMS_4.2_Understanding_the_needs_and_expectations_of_interested_parties.pdf) | Draft |
| 4.3 | [Determining the scope of the AI management system](evidence/clauses/4_context_of_the_organisation/AIMS_4.3_Determining_the_scope_of_the_AI_management_system.pdf) | Draft |
| 4.3a | [AI system inventory](evidence/clauses/4_context_of_the_organisation/AIMS_4.3a_AI_System_Inventory.pdf) | Draft |
| 5.2 | AI policy | Planned |
| 5.3 | Roles, responsibilities and authorities | Planned |
| 6.1.2 | AI risk assessment method | Planned |
| 6.1.3 | Statement of Applicability | Planned |
| 6.1.4 | AI system impact assessment | Planned |
| 6.2 | AI objectives | Planned |
| 8.2 | AI risk register and treatment plan | Private |
| 9.1 | Monitoring and measurement | Planned |
| 9.2 | Internal audit programme | Planned |
| 9.3 | Management review | Planned |
| 10.2 | Incident, nonconformity and change procedure | Planned |

## How it is run

- Facts about the live service are verified before they are written down.
- Every change goes through a pull request. A document is approved when the owner raises it to version 1.0.
- Internal audits are carried out by an independent peer reviewer.
- Documents are written offline and published here as PDFs, filed by the clause or control they answer.
- Secrets, infrastructure details and security weaknesses are never published. The risk register is kept privately.

Maintained by Shaid Hussain.
