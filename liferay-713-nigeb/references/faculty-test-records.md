<!-- File: Faculty-Test-Records.md -->

# Faculty Test Records

## Purpose
This file provides three ready-to-copy sample records for practical testing of:
- institute routing,
- ADT rendering,
- Asset Publisher filtering,
- profile CTA behavior.

## Important Note
These are test records for portal validation.
They are not an authoritative final affiliation list.
Real `screenName` values are used for routing validation, while institute binding remains a project-side test configuration until final approval.

## Sample Record 1 — disease

```yaml
recordTitle: "disease - ahangari - Sample Disease Faculty"
displayName: "Sample Disease Faculty"
screenName: "ahangari"
profileURL: "/web/ahangari"
siteKey: "disease"
instituteRef: "medical-biotech"
facultyStatus: "active"
validationStatus: "confirmed"
primaryResearchArea: "Medical Biotechnology"
secondaryResearchArea: "Faculty Listing QA"
biography: "Test record for disease institute routing and ADT card rendering."
publicationsURL: ""
sortOrder: 10
notes: "Uses a real screenName for routing validation; institute binding is test-only."
```

## Sample Record 2 — planet

```yaml
recordTitle: "planet - salmanian - Sample Planet Faculty"
displayName: "Sample Planet Faculty"
screenName: "salmanian"
profileURL: "/web/salmanian"
siteKey: "planet"
instituteRef: "agricultural-biotech"
facultyStatus: "active"
validationStatus: "confirmed"
primaryResearchArea: "Agricultural Biotechnology"
secondaryResearchArea: "Faculty Listing QA"
biography: "Test record for planet institute routing and ADT card rendering."
publicationsURL: ""
sortOrder: 20
notes: "Uses a real screenName for routing validation; institute binding is test-only."
```

## Sample Record 3 — ieb

```yaml
recordTitle: "ieb - molaverdi - Sample IEB Faculty"
displayName: "Sample IEB Faculty"
screenName: "molaverdi"
profileURL: "/web/molaverdi"
siteKey: "ieb"
instituteRef: "industrial-biotech"
facultyStatus: "active"
validationStatus: "confirmed"
primaryResearchArea: "Industrial and Environmental Biotechnology"
secondaryResearchArea: "Faculty Listing QA"
biography: "Test record for ieb institute routing and ADT card rendering."
publicationsURL: ""
sortOrder: 30
notes: "Uses a real screenName for routing validation; institute binding is test-only."
```

## QA Expectations
- The `disease` page must show only the first record.
- The `planet` page must show only the second record.
- The `ieb` page must show only the third record.
- Each card must show `displayName` and the `View Profile` CTA.
- No secondary CTA should appear while `publicationsURL` is empty.

## Negative Test Variant
To test suppression logic, duplicate one record and change:

```yaml
facultyStatus: "needs-verification"
```

Expected result:
- the record must not appear in the public listing.