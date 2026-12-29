# Set up email and LinkedIn tone

A short survey gives Demir Bot a separate writing style for each channel. Sharing a project fact across drafts is useful. Sharing an email signature with a public post usually is not.

You can try the surveys in one conversation without saving anything. The examples below use invented situations. No inbox access or LinkedIn connection is required.

[Compare an email and a LinkedIn post from the same project notes](../examples/professor-email/brief.md).

## Start here

Copy this request with either survey below. Use both surveys if you want two profiles.

> Ask me the survey questions one at a time. Let me choose an option, combine options or give my own answer. Then write two short drafts using the same sample facts and ask which feels more like me. Summarise my preferences for this channel. Show me the proposed profile and wait for approval before saving anything. Do not send or publish.

## Email survey

| Question | A | B | C |
| --- | --- | --- | --- |
| Who receives most of these emails? | Lecturers | Colleagues | Recruiters |
| How should the message open? | Ask directly | Give a sentence of context | Start with a personal greeting |
| How formal should it sound? | Formal | Friendly and professional | Conversational |
| How much detail belongs in the body? | One short paragraph | Two short paragraphs | Bullets for multiple requests |
| How should it end? | Direct question | Suggested next step | Brief thanks |
| Which sign-off do you prefer? | Kind regards | Best | Choose by recipient |

Try a draft with this situation. You have attached a report and want feedback on whether the methods section explains the dataset clearly. Ask for the same email to a lecturer and a teammate. Refine the differences in greeting, length and closing.

## LinkedIn survey

| Question | A | B | C |
| --- | --- | --- | --- |
| Who are you writing for? | Engineers | Recruiters | A mixed audience |
| What should lead the post? | A problem | A result | A personal observation |
| How technical should it be? | Plain language | One implementation detail | A deeper trade-off |
| What should the post sound like? | Reflective | Direct | Enthusiastic |
| Which format feels natural? | Short paragraphs | A story with one takeaway | A short list |
| How should it close? | A lesson learned | An open question | A link to the project |

Try a draft about a scanner that used to treat timeouts as unknown products. The new design offers a retry after a timeout and manual entry after a confirmed miss. Ask for two openings and choose one. Keep any performance claims out unless you have measurements.

## Review and save

Check the proposed rules against a second example. Keep tone separate from biography, project results and recipient details. Ask for an exception when a rule depends on the audience.

A sample profile might say “For lecturers, give one sentence of context, make the request explicit and close with a brief thank-you.” A LinkedIn profile might say “Open with the problem, include one technical decision and finish with the lesson.”

With your approval, a local setup can save the summaries in separate files under the [private profile directory](../plugins/demir-bot-pilot/skills/demir-bot/references/profile-loading.md).

| Channel | Profile file | Reader |
| --- | --- | --- |
| Email | `tones/email.md` | [Email tone](../plugins/demir-bot-pilot/skills/personal-writing/references/email/guide.md) |
| LinkedIn | `tones/linkedin.md` | [LinkedIn tone](../plugins/demir-bot-pilot/skills/personal-writing/references/linkedin/guide.md) |

The default base is `~/.codex/demir-bot-private/` unless you use a custom Codex home or profile directory. Keep the files outside the checkout. Review existing settings before merging changes, and save only the agreed preferences. On a client without access to the profile, paste the approved summary into the current conversation.

Style approval applies to wording. Sending an email or [submitting a LinkedIn post](buffer.md) is a separate decision.
