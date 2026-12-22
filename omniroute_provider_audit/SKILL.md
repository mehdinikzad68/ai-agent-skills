# OmniRoute Provider Audit

## Test each provider on both API paths before importing it

- Test every provider directly first with a small call on Chat Completions and a small call on Responses and read the exact error code per path before you call it broken.

- Report per model which path passes and which path fails and never declare a model or provider dead from a single path failure.

- Try each key the user holds for that provider before you report a 401, because the wrong key can look like a dead provider.

- Import only providers that pass at least one path and report each failed model by name with its exact error code and the path that produced it.

- Back up the gateway database before any direct database edit and restart the gateway after the edit, then confirm the new models appear in a live sync.

## Set rate limits below the published ceiling and verify them

- Set each connection limit a little below the published free limit so requests queue instead of hitting a 429.

- Read the limit back from the live gateway after any background worker writes it and restore the agreed value at once if it changed.

- Keep one limit per connection when a provider has several keys, so each key carries its own ceiling.

## Prune models only on evidence

- Remove a model only when it returns a not found or retired error, or when it needs new payment and the user holds no credit on that provider.

- Keep models on providers where the user already holds credit, even when the model looks paid, and ask the user when credit status is unclear.

- Treat a 429, a timeout or slowness as a live model that stays, and record it as unstable instead of deleting it.

- Set weak live models aside from every combo without deleting them, and list each one with its reason.

## Build combos only from models that passed a live test

- Build each combo only from models that answered a gateway test on the path the combo will use, and spread the models across several providers so one outage cannot stop the combo.

- Order the models in a combo by a current benchmark score and keep the fallback order as a priority chain with one retry and a two second pause.

- Name each combo for its use, such as coding, reasoning, fast chat, general use, vision, Persian writing or long context, and state when to use it.

## Replace a dead combo member after a failed retest

- Retest the same combo seat first when a member fails to respond and read the gateway log for which member failed and with what error and whether the fallback was tried.

- Replace only the dead member in the combo when the retest still fails and report the change with the member that was replaced and the member that replaced it and the live verification after the change.

- Choose the replacement from models that passed a live test on the path the combo uses.

- Keep this permission to the dead member only and never redesign the combo or change a working head under it and ask the user before any wider change.

## Report progress from live state

- Report after each phase with what was tested, what was imported, what was removed and what remains, and give the next phase by name.

- Claim a combo, a list or a limit only after you read it back from the live gateway, never from a plan or a background worker message.

- Answer in the language of the conversation and offer no other task while a long audit is still running.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Artificial Analysis](https://artificialanalysis.ai/) for current benchmark scores when you order models inside a combo. Carry the exact model names into the site and verify the scores there before you rank them.

## Alternatives for better results

- Ask the user which providers hold credit before you prune paid models, so a model with credit is never removed by mistake.

- Run a small pilot chat test on a new provider before you import its full model list, so a bad key is found early.

- Reuse the tested model list for a new combo instead of retesting every model, and retest only models that failed or changed since the last audit.
