## Appendix B — Category Naming Convention

### Primary Vocabulary
Institute

### Categories
| Display Label | Category Key | Maps To Site Key | Maps To Reference ID | Usage |
| :--- | :--- | :--- | :--- | :--- |
| Medical Biotechnology Institute | `inst-medical` | `disease` | `medical-biotech` | Primary listing category |
| Agricultural Biotechnology Institute | `inst-agricultural` | `planet` | `agricultural-biotech` | Primary listing category |
| Industrial & Environmental Biotechnology Institute | `inst-industrial` | `ieb` | `industrial-biotech` | Primary listing category |

### Optional Supporting Vocabulary
Faculty Status

### Supporting Categories
| Display Label | Category Key | Usage |
| :--- | :--- | :--- |
| Active | `status-active` | Public listing allowed |
| Inactive | `status-inactive` | Hidden from primary listing |
| Retired | `status-retired` | Optional archive use |
| Needs Verification | `status-needs-verification` | Never show in public listing |

### Naming Rules
- Use lowercase kebab-case for all keys.
- Never mix institute identity with research-topic tags.
- Assign exactly one primary institute category to each faculty record.
- Use tags only for secondary discovery, not for primary routing.