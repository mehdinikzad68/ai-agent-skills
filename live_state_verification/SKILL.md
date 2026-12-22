# Verify Live State Before You Claim Completion

## Check live state before any completion claim

- Run a live read that proves the claimed result before you report it as done.

- Quote the exact live evidence in your report such as the command output or the file hash or the test count or the HTTP status.

- Describe work that is planned or started as planned or started and never as done until the live read proves it.

- Treat a message from a background worker or a plan or an earlier claim as unproven until you read the live state yourself.

- Say plainly what remains untested when a step could not be verified and name the check that would verify it.

## Transcribe identifiers exactly

- Copy every pairing code and model name and file hash and file path character by character from the source you read.

- Copy every command key and structured plan shape verbatim from a proven machine read example and never rewrite it from memory.

- Match every command key against the executor schema before you present a plan for approval and fix any mismatch before you present it.

- Read the identifier back against the source before you send it on and flag any digit that does not match.

- Use the exact model name the user gave and never replace it with a similar model name from memory.

- Ask the user to confirm an identifier that came through speech recognition or a garbled transcript before you act on it.

## Recompute totals from their components

- Recompute every total from its named components each time you report it and never reuse a total from an earlier message after new input arrives.

- Name each component separately before you give the total such as signup credit and coupon and referral reward and spend.

- Treat a dashboard screenshot balance as a snapshot at that moment and never add a later coupon or referral to it without stating the snapshot time and the new components.

- Keep a coupon and a referral reward as separate components and never merge two different rewards into one line.

- Check the arithmetic digit by digit before you send the total.

## Edit non-ASCII files byte safely on the laptop

- Never rewrite a file that holds Persian or other non-ASCII text through a default text reader or writer on the laptop.

- Write such a file only through a byte safe UTF8 write that preserves the original characters.

- Read the file back after the edit and compare its hash or its changed lines with the intended change.

- Run the related tests after a non-ASCII edit and report the test result before you claim the build is fixed.

## Report progress from live state only

- Report a number only when you can name the live source that produced it.

- Give no progress percentage and no file size and no time estimate without a live reading behind it.

- State what you observed in the current run and keep it separate from what an earlier run observed.

- Correct a wrong claim at once in the same conversation and name the live evidence that replaces it.

## Treat an interrupted transport as unknown, not failed

- Report a timed out command, a broken pipe or a stalled guest as unknown and name the work that was running.

- Re-check the live state after a few minutes before you report the work as failed.

- Wait a few minutes before a destructive remedy such as shutting down a guest and run it only on the user's order.

- Read the installed version or the process state first and never report an install or update as failed from a broken pipe alone.

## Treat a removed answer as absent, not as a ban

- Treat a removed earlier answer as absent and never cite it as the reason a fresh check cannot run.

- Run the fresh live check the user just ordered when the live state allows it and report only what that check found.

- Name the blocker and the fresh checks that will run once it clears when a check cannot run now instead of declining the request.

## Available connectors

- [Tailscale](/opt/hatch/connectors/tailscale/CONNECTOR.md) for reaching the laptop and other private services to read live state.

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for checking repository state and build results that do not need a local clone.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to confirm an ambiguous identifier before you spend a build or a test run on it.

- Run a small live check on one file or one command before you apply the same change across many files.

- Keep the live evidence beside the claim in your report so a later session can recheck it without repeating the work.
