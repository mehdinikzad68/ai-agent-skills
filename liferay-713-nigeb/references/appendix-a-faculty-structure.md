## Appendix A — Faculty Profile Structure Specification

### Structure Name
Faculty Profile

### Structure Purpose
This structure stores standardized faculty records for institute-based listing, profile linking, and controlled publication.

### Required Fields
| Field Label | Field Name | Type | Required | Allowed Values / Rule | Purpose |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Display Name | `displayName` | Text | Yes | Full public name | Card title and detail page |
| Screen Name | `screenName` | Text | Yes | Must match existing user/profile URL slug | URL validation and identity match |
| Profile URL | `profileURL` | Text | Yes | Prefer `/web/[screen-name]` | Direct profile link |
| Institute Ref | `instituteRef` | Select | Yes | `medical-biotech`, `agricultural-biotech`, `industrial-biotech` | Primary institute binding |
| Site Key | `siteKey` | Select | Yes | `disease`, `planet`, `ieb` | System routing map |
| Faculty Status | `facultyStatus` | Select | Yes | `active`, `inactive`, `retired`, `needs-verification` | Publication control |
| Validation Status | `validationStatus` | Select | Yes | `confirmed`, `inferred`, `proposed` | QA and audit control |

### Optional Fields
| Field Label | Field Name | Type | Required | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| Primary Research Area | `primaryResearchArea` | Text | No | Short descriptor for listing |
| Secondary Research Area | `secondaryResearchArea` | Text | No | Supporting descriptor |
| Biography | `biography` | Rich Text | No | Detail page body |
| Publications URL | `publicationsURL` | Text | No | External or internal publication link |
| Email | `email` | Text | No | Contact display if approved |
| Sort Order | `sortOrder` | Integer | No | Manual ordering in listings |

### Data Rules
- `instituteRef` and `siteKey` must always match.
- Records with `facultyStatus = needs-verification` must not appear in public listings.
- Records with `validationStatus != confirmed` must be reviewed before final publication.
- `displayName` alone is not enough; `screenName` or `profileURL` is mandatory.