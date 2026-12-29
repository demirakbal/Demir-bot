# Set up email and LinkedIn tone

A short survey gives Demir Bot a separate writing style for each channel. Sharing a project fact across drafts is useful. Sharing an email signature with a public post usually is not.

You can try the surveys in one conversation without saving anything. The examples below use invented situations. No inbox access or LinkedIn connection is required.

## Start here

Ask **“Set up my email tone”** or **“Start the LinkedIn tone survey”**. Each [built-in survey](../plugins/demir-bot-pilot/skills/demir-bot/references/setup.md#4a-email) has six questions. Choose an option, combine answers or write your own. Skip anything you like.

## Email survey

Try a draft with this situation. You have attached a report and want feedback on whether the methods section explains the dataset clearly. Ask for the same email to a lecturer and a teammate. Refine the differences in greeting, length and closing.

## LinkedIn survey

Try a draft about a scanner that used to treat timeouts as unknown products. The new design offers a retry after a timeout and manual entry after a confirmed miss. Ask for two openings and choose one. Keep any performance claims out unless you have measurements.

## Review and save

Check the proposed rules against a second example. Keep tone separate from biography, project results and recipient details. Ask for an exception when a rule depends on the audience.

A sample profile might say “For lecturers, give one sentence of context, ask one question and sign off with ‘Kind regards,’ followed by my name on the next line.” A LinkedIn profile might say “Open with the problem, include one technical decision and finish with the lesson.”

With your approval, a local setup can save the summaries in separate files under the [private profile directory](../plugins/demir-bot-pilot/skills/demir-bot/references/profile-loading.md).

| Channel | Profile file | Reader |
| --- | --- | --- |
| Email | `tones/email.md` | [Email tone](../plugins/demir-bot-pilot/skills/personal-writing/references/email/guide.md) |
| LinkedIn | `tones/linkedin.md` | [LinkedIn tone](../plugins/demir-bot-pilot/skills/personal-writing/references/linkedin/guide.md) |

The default base is `~/.codex/demir-bot-private/` unless you use a custom Codex home or profile directory. Keep the files outside the checkout. Review existing settings before merging changes, and save only the agreed preferences. On a client without access to the profile, paste the approved summary into the current conversation.

Style approval applies to wording. Sending an email or [submitting a LinkedIn post](buffer.md) is a separate decision.
