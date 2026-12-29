# Projects that informed Demir Bot

Thanks to the maintainers and contributors of the following projects. Each link points to the revision reviewed for this update. The owner and repository identify the upstream project. The final column describes the idea used in Demir Bot.

The new workflows and Python examples were written for this project. None of these 20 upstream packages is bundled or installed. The license column records what was identifiable from the root LICENSE file. An unconfirmed entry gives no permission to reuse upstream material.

| ID | Owner and project | License observed | Demir Bot workflow | Idea |
| --- | --- | --- | --- | --- |
| S01 | [w93139/rag-eval-workflow](https://github.com/w93139/rag-eval-workflow/tree/3c003258658d4721430c29e3e0638c9f3c1260ec) | MIT | AI and RAG Evaluation | Score retrieval rank separately from answer support. |
| S02 | [akashp1712/screenrec-bug-repro](https://github.com/akashp1712/screenrec-bug-repro/tree/86cf901ffbb4528a03179cf8d1087a9872d9b951) | MIT | Visual Debugging | Find the first visible mismatch in a sequence of recorded events. |
| S03 | [invlwz/software-testing-skill](https://github.com/invlwz/software-testing-skill/tree/2db9fa4c79ea94d1ebb6a2da7152ecd81f3c9fb0) | MIT | Visual Debugging and QA | Isolate the shortest repeatable failure and check a known good case. |
| S04 | [avito-tech/component-eval-kit](https://github.com/avito-tech/component-eval-kit/tree/a6d598298eb8b15ef9cc4c10e1424dfb6c464c4e) | MIT | AI and RAG Evaluation and QA | Separate component inputs, outputs and reviewer labels. |
| S05 | [mohamed-khairy-5i/trigger-doctor](https://github.com/mohamed-khairy-5i/trigger-doctor/tree/0abbc13e1f7cb1696ad54a57460236837ca7595c) | MIT | Agent Configuration Review | Compare direct, negative and ambiguous requests. |
| S06 | [fonecc/skill-trigger](https://github.com/fonecc/skill-trigger/tree/73538c2af066f519262482d60cdd358fad806a29) | MIT | Agent Configuration Review | Check duplicate names, competing descriptions and size. |
| S07 | [BaherTamer/apple-research-skill](https://github.com/BaherTamer/apple-research-skill/tree/d7c12699704a5f205a5e759029faf6c0e0027a79) | MIT | SwiftUI | Check minimum OS, API availability and fallbacks. |
| S08 | [alvisevivian/swiftforge](https://github.com/alvisevivian/swiftforge/tree/2b99245aa6f5ccdae3cd47dd117ebdb0cf36e648) | MIT | SwiftUI | Trace cancellation and prevent stale updates. |
| S09 | [uxpilot-ai/user-interview-skill](https://github.com/uxpilot-ai/user-interview-skill/tree/7f550e1019bf35375cfa7ff704e35481d4e0268e) | Apache 2.0 | Requirements Discovery | Separate interview observations, follow-up questions and inferences. |
| S10 | [Charliecl-Lau/HireReady](https://github.com/Charliecl-Lau/HireReady/tree/298aa02b3cbb3a8a44f92655c964326437a97531) | MIT | Personal Writing | Compare job requirements with evidence and identify gaps. |
| S11 | [Fable-Forge/show2build](https://github.com/Fable-Forge/show2build/tree/31d9ae7a0f77ee29930e92e9e58a23f3144d8cf8) | Unconfirmed | Demonstration-Based Development | Turn recorded interactions into requirements and identify workarounds. |
| S12 | [OudexSA/skillveriq](https://github.com/OudexSA/skillveriq/tree/ebab8dfbbe4e87301de900e1ba87124b986e1488) | MIT | Repository to Skill | Check command examples against a selected revision. |
| S13 | [JLSteenwyk/iris](https://github.com/JLSteenwyk/iris/tree/b06c611ad311ceb875e5253aeb75fe9481b49d3b) | MIT | Scientific Visualization | Recompute group counts before chart export. |
| S14 | [felipesalinasr/show-my-code](https://github.com/felipesalinasr/show-my-code/tree/acfacc795f5fdcbb1cfb50f470ff9ec45ff7c4ea) | MIT | Project Demonstrations | Connect a runnable example to a walkthrough and printable guide. |
| S15 | [caru-ini/stack-diagram](https://github.com/caru-ini/stack-diagram/tree/f964cb366db4eb65f98c4a754321ca6a349cdc1d) | MIT | Project Demonstrations and Documentation | Trace input through the scorer to a stored report. |
| S16 | [Motionsites-AI/cinematic-scroll](https://github.com/Motionsites-AI/cinematic-scroll/tree/31a0f83770e50f689eb3f6c6cd28430b2f31a47f) | MIT | Frontend and Project Demonstrations | Keep scroll effects optional and offer a static alternative. |
| S17 | [sebastianhaba/book-to-course-skill](https://github.com/sebastianhaba/book-to-course-skill/tree/f8a6946335aaca44ae55052ee04bacfad2442940) | MIT | Interactive Learning | Create cited lessons, recall prompts and optional progress storage. |
| S18 | [Andy-LZH/citation-snowball](https://github.com/Andy-LZH/citation-snowball/tree/5b3cc970e578e6b64d81d13a3685a80a2efa1a48) | MIT | Deep Research | Expand references in both directions and check bibliographic metadata. |
| S19 | [muxuuu/paper-idea-arena](https://github.com/muxuuu/paper-idea-arena/tree/d6c743977010eab4cbf820682059b7353c5bf56e) | MIT | Deep Research | Compare ideas and anonymized studies under one rubric. |
| S20 | [KainingYing/research-integrity-audit](https://github.com/KainingYing/research-integrity-audit/tree/8b19649ad44d8860cbc09745125d4071fe6bc026) | Unconfirmed | Deep Research | Audit the evidence behind claims, methods and charts. |

## Reuse and dependencies

Check the upstream revision, license and required notices before importing any third-party implementation. Review installation scripts, network access, potential charges and the data each service receives. The default examples use Python’s standard library. Repository inspection also needs Git. Optional PDF and MP4 exports use ReportLab, Pillow and FFmpeg. The launcher previews locally and sends a request to Codex only with `--run`.

See [bundled resources](../RESOURCES.md) for existing adaptations and retained notices, [workflow examples](../examples/README.md) for usage and [recovery](update-and-recovery.md) for reverting a package change.

## Repository structure

[Affaan Mustafa’s ECC](https://github.com/affaan-m/ECC/tree/b5aa19e15c8fd370319ea22f8d1104d42aa0af34) informed the separation of skill instructions, runnable examples and repository tests. The plugin keeps its existing Codex package path.
