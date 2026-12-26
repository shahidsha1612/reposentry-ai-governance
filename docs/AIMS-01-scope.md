---
doc_id: AIMS-01
title: AI Management System Scope
subtitle: What the RepoSentry AI management system covers, what it leaves out, and why.
version: "0.1"
status: Draft
classification: Internal
owner: Shaid Hussain
approver: Shaid Hussain
issue_date: 26 December 2026
next_review: "[CONFIRM: review date]"
clauses: Clause 4.3, informed by 4.1 and 4.2
---

## 1. Purpose

This document sets the boundary of the RepoSentry AI management system (AIMS). It tells readers which AI uses, activities, places and suppliers are governed, and which are left out.

## 2. Scope statement

> The AI management system covers the design, development, testing, operation, monitoring and retirement of the AI functions in RepoSentry, a web service that scans software repositories for security risks. It includes the AI functions listed in section 4, the live website and its hosting, the data sent to and received from the AI supplier, and the use of AI tools to build and run the service.

## 3. Organisation covered

RepoSentry is owned and operated by Shaid Hussain, who is accountable for the AIMS. There is no separate governance team. The controls for that are in section 9.

[CONFIRM: is RepoSentry run by you personally, or through a registered company?]

## 4. AI functions in scope

The full record of each function is kept in AIMS-02, the AI System Inventory.

| ID | AI function | What it does | Our role |
| --- | --- | --- | --- |
| AI-01 | Scan review | Reads selected files and reports what looks dangerous and how severe it is | Producer and provider; Anthropic customer |
| AI-02 | Report summary | Writes the overall summary that users read first | Producer and provider; Anthropic customer |
| AI-03 | Code fix | Rewrites a file and opens a pull request for the repository owner to approve | Producer and provider; Anthropic customer |
| AI-04 | Size check | Sends file content to the model supplier to measure its size. It makes no judgement about the code | Anthropic customer |
| AI-05 | AI development tools | Helps write code and carry out maintenance, which can include access to live systems | AI customer |

[CONFIRM: the list matches the code running on the live server, not only the code in GitHub]

Fixed rules, with no AI, find known secrets, check dependencies, check repository authors and calculate the score. They are included where they feed an AI function or where AI results change the score.

## 5. Context

### 5.1 Issues that affect the AIMS

| Issue | Why it matters |
| --- | --- |
| Users rely on the report to decide if software is safe | A missed or misjudged risk could lead to real harm |
| Repositories contain text written by strangers | That text could try to influence the AI |
| The AI model belongs to an outside supplier | Its behaviour, terms or availability could change |
| One person builds, runs and governs the service | Independent checking and cover are limited |
| Law and guidance on AI are changing | Duties need regular review |

### 5.2 Interested parties and what they need

| Interested party | What they need |
| --- | --- |
| Users | Accurate results, honest limits and safe handling of their code |
| Repository owners and authors | Fair treatment, and clear notice that a proposed fix was written by AI |
| Regulators, including the Information Commissioner | Lawful use of personal data, and records that show it |
| Suppliers | Use of their services within the agreed terms |
| Potential business customers | Evidence that AI risks are managed |

[CONFIRM: do you have users in the EU?]

## 6. Places and environments

- The live website and its server, hosted on Oracle Cloud [CONFIRM: hosting region]
- The database that stores accounts and reports [CONFIRM: provider and region]
- The source code repository and automated workflows on GitHub
- The computers used to develop and maintain the service

## 7. Dependencies

These suppliers sit outside our control, so they are managed as suppliers.

| Supplier | What RepoSentry relies on it for |
| --- | --- |
| Anthropic | The AI model used by AI-01 to AI-04 |
| GitHub | Sign-in, repository access, pull requests and source code hosting |
| Oracle Cloud | Hosting of the live service |
| Database host | Storage of accounts and reports |
| OSV.dev | Known vulnerability data |
| Stripe | Payments |

## 8. Exclusions

| Excluded | Reason | Condition |
| --- | --- | --- |
| The alternative scan pipeline, which runs an AI agent | The live service does not use it | It must stay switched off in the live service. Turning it on is a scope change and needs review first |
| AI-based checking of secret severity | It exists only in the alternative pipeline | Same as above |
| Training of AI models | RepoSentry does not train models | Review if this changes |
| The internal workings of the supplier's model | We cannot see or control them | Managed through supplier review and our own testing |

## 9. Governing the AIMS with one person

- An independent peer carries out the internal audit. The owner does not audit their own work.
- Each approval is recorded in version control with a date and a reason.
- Results that do not meet the target are recorded, not removed.

[CONFIRM: name of the peer reviewer, once they have agreed]

## 10. When this scope is reviewed

At least once a year, and before any of these changes:

- A new AI function, or a new use of an existing one
- A new AI model or supplier
- A change of hosting, or users in a new country
- A serious AI incident

## 11. Linked documents

| ID | Document | Status |
| --- | --- | --- |
| AIMS-02 | AI System Inventory | Next to be written |
| AIMS-03 | AI Policy | Planned |
| AIMS-09 | Statement of Applicability | Planned |

## 12. Version history

| Version | Date | Author | Change |
| --- | --- | --- | --- |
| 0.1 | 26 December 2026 | Shaid Hussain | First draft for review |
