# Domains

| Tier | TLDs | Rule |
|---|---|---|
| Required | `.ir`, `.com` | Both checked; missing either needs Mehdi's explicit decision |
| Common, by category | `.co`, `.io`, `.ai`, `.app`, `.dev`, `.net`, `.org` | Tech/AI: `.ai/.io`; consumer app: `.app`; nonprofit: `.org` |
| Defensive | `get/use` prefixes, hyphenated variant, `.co.ir` for a registered company, category TLDs | Finalist only, with Mehdi's approval |

## `.ir` rules (IRNIC)

Latin letters, digits and hyphens only; 3–63 characters; hyphen not at start, end, or doubled.
Names of state bodies, cities, and religious/political terms are reserved or prohibited; some
registrations need an undertaking and documents. A Persian brand name therefore needs its fixed
Latin transliteration before any domain work.

## Checking

Use `scripts/check_availability.py`. Statuses are `available` / `taken` / `unclear` only.
RDAP 404 = available, 200 = taken, anything else = unclear. `.ir` whois is interpreted
conservatively; ambiguity = unclear. Network errors, 403 and 429 are never converted into a
verdict. Record method, time and evidence summary in the package. Registration itself is
never done by this skill.
