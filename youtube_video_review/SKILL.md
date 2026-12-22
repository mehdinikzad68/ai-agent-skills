# Review YouTube Videos for the User's Projects

## Identify every video through the live browser first

- Send identification of each video to `browser.browse` on the user's device browser and never start with a direct text read of a YouTube watch page.

- Run the live browser tasks for identification yourself and never hand identification to a subagent, because a subagent cannot run the live browser and will fall back to text reads instead.

- Group a batch into sets of twenty videos or fewer for one browser task and keep each set read only with no sign in, membership or install.

- Read each video title from its own watch page and never trust a channel tab list for titles, because a tab list can show the wrong title for the right video ID while duration and view count still match.

- When a tab list and a watch page disagree on a title, hold the scores, verify one video independently on its watch page, and rebuild any priority order from watch-page titles before presenting the batch.

- Take a Short's duration and date from its own watch page, because the Shorts tab shows neither.

- Use the laptop browser for a batch and the mobile browser for a single video when the user asks for the mobile route.

- When a direct read fails with HTTP 429, treat it as proof the cloud route is rate limited and switch to the live browser instead of retrying other text fetch routes.

- Keep the device on while a live browser task runs and tell the user when the task has finished and the device can be switched off.

- Start the live browser route at once when it is the known working route and never offer it as a choice the user must pick first.

- Label a video you could not identify as unidentified and never as rejected.

- Never invent a title, channel, date, duration or score for an unidentified video.

- Record the video ID of every unidentified video and the route that failed so a later run can retry only those IDs.

## Score each video against the user's verified system

- Score each identified video from 0 to 10 for what is new and usable in the user's projects and name the single best video of each batch.

- Check the user's current project memory before you claim a finding is new or already built in the user's system.

- Count a model or free route as real only when an official model ID, pricing page or manufacturer announcement establishes it.

- Judge every free tier against the user's current verified system, data policy and expiry dates before you call it useful.

- Flag vendor numbers as vendor claims when no independent source confirms them and never present them as measured facts.

- Name what is new for the user's projects in plain terms and separate it from background method that the projects already have.

## Present the result so the user can act

- Give each video its ID, title, channel, publish date, duration and score and keep the list in the same order as the user's links.

- Report the count of identified videos and the count of unidentified videos at the top of the report.

- Deduplicate repeated links before scoring and say which ID was the repeat.

- Present applicable findings as proposals only and change nothing in a project until the user approves it.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [YouTube](https://www.youtube.com/) for reading a video page and its title, channel, date, duration and description. Carry the exact video IDs into `browser.browse` on the user's device browser and verify each field there instead of trusting a search snippet.

- Search results can point to a secondary source for a video that the live browser could not open. Verify the title and channel against that source and say the identification is secondary.

## Alternatives for better results

- Ask the user for the channel name when a link is a channel page so the review can cover its newest videos instead of one link.

- Use a transcript or a chapter list when one is available to score a long video from its content instead of its title alone.

- Compare a free course against the user's system item by item when the user asks for gaps instead of a single score.
