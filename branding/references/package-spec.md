# Brand package spec v2

One folder per brand; the skill always reads it first and writes results into it.

```
<brand>/
  brand.yaml          # manifest (schema below)
  context.md  positioning.md  naming.md  clearance-ir.md  clearance-global.md
  identity.md  voice.md  guidelines.md  audit.md
  evidence/           # dated screening evidence per source
  assets/             # logo, palette, type, exports
```

```yaml
schema_version: 2
slug: "hoshdad"               # manual Latin, required, never auto-derived from Persian
name_fa: "هوش‌داد"
name_en: "Hoshdad"
transliteration: "hoshdad"
transliteration_variants: ["hooshdad", "hosh-dad"]
one_liner: ""
markets: ["iran"]             # iran | global
languages: ["fa", "en"]
nice_classes: []
status: "draft"               # draft | active | archived
clearance:
  iran_trademark: "unclear"   # clear | risk | taken | unclear
  global_trademark: "unclear"
  checked_at: ""
domains: {}
handles: {}
artifacts:
  context: false
  naming: false
  positioning: false
  identity: false
  voice: false
  guidelines: false
created: "2026-12-10"
updated: "2026-12-10"
```

Rules: temporary names allowed for unnamed brands; all strings safely quoted; the file is
re-parsed after every write; screening evidence is kept separately with URL and date.
Create with `scripts/brand_package.py init`; it refuses to overwrite an existing package.
