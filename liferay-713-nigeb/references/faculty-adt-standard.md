<!-- File: Faculty-ADT-Standard.md -->

# Faculty ADT Standard

## Purpose
This file is the canonical knowledge source for rendering faculty listings with Asset Publisher and Application Display Templates in the NIGEB portal.

## Scope
- Listing pages for institute-level faculty cards
- Faculty records based on a `Faculty Profile` structure
- LTR-only rendering for the English portal
- Category-based filtering as the primary routing rule

## Rendering Contract
- Target widget: `Asset Publisher`
- Target template type: `Application Display Template`
- Content source: `Web Content`
- Structure name: `Faculty Profile`
- Display mode: faculty card listing
- Language direction: `LTR`
- UI language: English

## Required Data Contract
The ADT expects these fields to exist in each record:

| Field Name | Required | Usage |
| :--- | :--- | :--- |
| `displayName` | Yes | Main title on card |
| `screenName` | Yes | Identity and validation |
| `profileURL` | Yes | Profile CTA link |
| `siteKey` | Yes | System routing key |
| `instituteRef` | Yes | Institute binding |
| `facultyStatus` | Yes | Publication control |
| `validationStatus` | Yes | QA control |
| `primaryResearchArea` | No | Subtitle |
| `secondaryResearchArea` | No | Optional supporting text |
| `biography` | No | Optional excerpt |
| `publicationsURL` | No | Optional secondary CTA |
| `sortOrder` | No | Manual ordering |

## Core Rules
- Render only records where `facultyStatus = active`.
- Render only records where `validationStatus = confirmed`, unless a staging exception is explicitly approved.
- Do not render records with missing `screenName`.
- Do not render records with missing `profileURL`.
- Do not render duplicate `screenName` values.
- Use Category as the primary filter, not Tag.

## Institute Routing Map
| Site Key | Expected Institute Category |
| :--- | :--- |
| `disease` | `inst-medical` |
| `planet` | `inst-agricultural` |
| `ieb` | `inst-industrial` |

## Visual Output Contract
Each faculty card should render in this order:
1. `displayName`
2. `primaryResearchArea` if present
3. Short `biography` excerpt if present
4. Primary CTA linking to `profileURL`
5. Optional secondary CTA linking to `publicationsURL`

## CTA Rules
- Primary CTA label: `View Profile`
- Secondary CTA label: `Publications`
- Hide secondary CTA when `publicationsURL` is empty

## Governance Rules
- This file overrides ad-hoc rendering choices for faculty listing pages.
- Any new ADT for faculty cards must stay compatible with this field contract.
- If a field is removed or renamed, this file must be updated before rollout.

## Non-Goals
- This file does not define Category creation steps.
- This file does not define Web Content Structure admin paths.
- This file does not authorize use of custom unverified widgets.