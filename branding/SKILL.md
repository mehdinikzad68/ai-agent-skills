# Branding — Persian/English, Iran/Global (trial, 2026-12-10)

Adapted from `cofoundy/brand-skills` (MIT, reviewed at `a2d91bf`) with a self-written
Persian/Iran layer and a rewritten availability engine. Design document:
`~/workspace/your_files/branding-skill-design-fa.md`. **Status: TRIAL** — first real use is
evaluating the Hami Darman candidate names; promote or remove after that comparison.
Upstream `LICENSE` and `NOTICE` are preserved in this folder.

## Hard rules (override anything in references)

1. **Profile first.** Every run starts by fixing market (`iran` | `global` | `iran-global`),
   name language (`fa` | `en` | `fa-en`), category and Nice classes. All checks derive from it.
2. **No registration, purchase, publication or messaging** without Mehdi's explicit order.
   Conflict screening is evidence-based screening, never a registrability guarantee.
3. **Three-state verdicts only:** `available` / `taken` / `unclear` for domains and handles;
   `clear` / `risk` / `taken` / `unclear` for trademark screening. Network errors, 403/429
   and ambiguous pages are `unclear`, never `available` or `taken`.
4. **Prior art before availability.** A free domain or handle never means a free name.
5. **Iranian sites** (trademark registry, official gazette, IRNIC) are checked in Mehdi's
   Windows Edge device browser, never the cloud browser and never by script.
6. **Nothing hidden, no automatic subagents.** Candidate lists are saved in the brand package
   and shown on request; parallel subagent dispatch needs Mehdi's approval.
7. **Candidate names leave the machine** during availability checks (whois/RDAP/GitHub/npm).
   Say so before running them. No other data is sent.
8. **Persian output** follows Mehdi's formal-writing standard; project glossaries lock terms
   (e.g. «راستی‌آزمایی» in Regito, «محرمانه و محفوظ» in Dideban).

## Modes and routing

| Mode | Load |
|---|---|
| `new` — idea/product without a name | `references/context.md`, `positioning.md`, `naming-core.md`, then `naming-fa.md` and/or `naming-en.md`, `evaluation.md` |
| `evaluate` — existing candidate names | `references/evaluation.md` + the language file(s) |
| `validate` — one name + industry + market | `references/clearance-ir.md` and/or `clearance-global.md`, `domains.md` |
| `identity` — name fixed | `references/identity.md` |
| `voice` | `references/voice.md` |
| `guidelines` | `references/guidelines.md` |
| `audit` | `references/guidelines.md` + `positioning.md` |

Load only the references the current step needs. Always read the brand package first when one
exists (`references/package-spec.md`); create it with `scripts/brand_package.py` when it does not.

## Pipeline order

profile → context → positioning → naming (metaphors → candidates → kill gates → prior art →
availability → scoring → finalists) → identity → voice → guidelines. Present 3–5 finalists with
reasons, evidence-backed availability, risks and one clear recommendation; recommend sitting
with finalists for 24 hours before deciding.

## Scripts

- `python3 scripts/brand_package.py init --out <dir> --slug <latin-slug> [--name-fa …] [--name-en …] [--one-liner …] [--markets iran,global] [--languages fa,en] [--date YYYY-MM-DD]`
  Slug is manual Latin and required; never auto-derived from a Persian name. Refuses overwrite.
- `python3 scripts/check_availability.py <name> [--tlds ir,com,co,io,ai,app,dev,net,org] [--handles telegram,github,npm,instagram]`
  JSON output, three-state statuses. Instagram always returns `unclear` from the script;
  it must be checked in a browser.
