# Preflight a Pinned Model Before a Costly Attempt

## Name the pinned seat before you test it

- List every seat the attempt pins to a model, with the exact model name and the provider and gateway route it will use.

- Copy each model name character by character from the attempt plan and never replace it with a similar name from memory.

- Note the attempt cap and how many attempts remain, so a failed preflight never silently spends one.

## Run a small live test on both paths

- Send one small test call on Chat Completions and one small test call on Responses for the exact pinned model before the attempt starts.

- Keep each test call tiny, with only enough tokens to prove the model answers.

- Record the exact error code and the path that produced it for any failure, and never declare a model dead from a single path failure.

- Treat a 403 or a quota error as a seat failure, not as a prompt problem, and stop the attempt before it starts.

## Read the actually served model from the gateway log

- Read the gateway call log for each test call and record the model that actually served it.

- Treat the test as failed when the log shows a substitute model instead of the pinned model, even when the call returned a success status.

- Treat a listed model as unproven until a test call shows it answering under its own name.

## Decide before you spend an attempt

- Start the attempt only when the pinned model answers on at least one path under its own name in the log.

- Switch the seat to a model that passed its preflight when the pinned model fails, and get the user to approve the switch when it changes the agreed plan.

- Re-run the preflight before each new attempt, because quota and availability change between attempts.

- Report the preflight result with the model name, the passing path, the actually served model and the tokens used, before you report the attempt result.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Test the fallback seat in the same preflight round, so a switch costs no extra waiting.

- Keep the preflight result beside the attempt plan, so a later session can see which seat was proven without retesting it.
