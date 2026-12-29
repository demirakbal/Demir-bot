# One project, two audiences

This fictional scenario uses the [three queries from the retrieval demo](../../docs/workflows.md#reproduce-the-retrieval-example). Try this prompt with the [email and LinkedIn surveys](../../docs/tone-setup.md).

> I’m writing up a search experiment. My system passes the first two search results to an assistant. For one question, the right page ranked second. For another, it ranked third. The source had no answer to the last question, so I reported that case separately.
>
> Draft a short email to Professor Ellis. I’ve attached my draft report. Ask whether Section 2 makes it clear why I calculated the hit rate using two of the three questions. Thank the professor and sign off with “Kind regards,” followed by “Demir Akbalikci” on the next line.
>
> Then draft a LinkedIn post for developers about the page that ranked third. Give readers one debugging tip. Leave out the professor, the report and my email signature. Keep both as drafts.

Compare the [email](representative-output.md) and [LinkedIn post](linkedin.md). The professor can answer a specific question by reading one section. The developer can try the debugging tip without seeing the report.
