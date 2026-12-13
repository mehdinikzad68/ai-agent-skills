# Canonical Source Audit

## Identify the canonical set first

- List the founding document, roadmap, charter, project index, decision records and current project memory before judging completeness.

- Treat summaries and alignment notes as pointers to canonical sources rather than substitutes for them.

- Record which source controls each topic when sources disagree and prefer the newest explicit user decision for scope and approval state.

- Search the project for aliases, translated names and older phase labels before concluding that a topic is absent.

## Enumerate before evaluating

- Extract every numbered phase, section, stage and named commitment from the canonical sources into a working checklist.

- Preserve the original count and labels exactly and do not merge, rename or renumber approved items for presentation convenience.

- Mark each item as built, partial, missing, reserved, deferred or not approved using evidence from the current project state.

- Keep reserved and not approved items visible in the audit even when they are outside the current build queue.

## Verify extraction quality

- Use a byte safe or otherwise reliable extraction route when terminal output garbles non-ASCII text or truncates a document.

- Distinguish not found in a reliable full text search from not visible in a damaged or partial extraction.

- Recheck surprising absences against the source file, its index entry and any linked decision record before reporting them.

- Quote or cite the canonical heading or decision that establishes each load bearing item.

## Reconcile and present the audit

- Compare the checklist count with the canonical source count before presenting conclusions.

- Name every omitted, reserved, deferred and not approved item explicitly instead of folding it into a general summary.

- Separate evidence of implementation from evidence of approval and never treat an internal design or summary as approval to build.

- State which canonical sources were read, which could not be read reliably and what check would settle any remaining absence claim.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for checking repository documents, issues and merged changes when the canonical set lives in a repository.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user which document is canonical when two current sources claim the same authority and the conflict changes the verdict.

- Run the checklist against one known complete section first when extraction quality is uncertain.

- Keep the working checklist beside the audit notes so a later session can recount it without repeating the search.
