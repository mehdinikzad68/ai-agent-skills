## Appendix C — ADT Configuration Specification

### Template Name
Faculty Card - Institute Listing

### Target Renderer
Asset Publisher

### Content Source
Web Content based on `Faculty Profile` structure

### Primary Filter Strategy
Category-based filtering only

### Filtering Rule
Each institute landing page must display only records assigned to its matching `Institute` category.

### Display Logic
- Show `displayName` as the main title.
- Show `primaryResearchArea` as the subtitle if available.
- Show a profile button only when `profileURL` is not empty.
- Hide records where `facultyStatus` is not `active`.
- Hide records where `validationStatus` is `proposed` or `inferred`, unless explicitly approved for staging.

### Visual Rules
- LTR only
- English UI labels
- Compact faculty card layout
- Consistent CTA label for profile access
- No RTL logic in this template

### Institute-Level Binding
- `/web/disease/1/` → `inst-medical`
- `/web/planet/1/` → `inst-agricultural`
- `/web/ieb/1/` → `inst-industrial`

### Recommended Output Blocks
1. Faculty name
2. Research area
3. Short biography excerpt
4. Profile link
5. Optional publications link

### Governance Rules
- Do not render records with missing `screenName`.
- Do not render duplicate faculty entries.
- Do not use custom widgets with unverified status for this listing.