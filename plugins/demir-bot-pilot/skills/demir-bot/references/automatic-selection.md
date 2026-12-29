# Choose a workflow from a request

With Python 3.11 or later, run the launcher from a checkout. No project instructions or background process are required.

~~~sh
router=plugins/demir-bot-pilot/skills/demir-bot/tools/route.py
python3 -B "$router" "Check the labels on my research plot"
python3 -B "$router" --json "Quiz me on my notes"
~~~

The preview runs locally. The first request selects Scientific Visualization. The second returns an Interactive Learning prompt. The launcher checks an explicit shortcut first, including older names. Otherwise it matches common phrases in the first 3,000 normalized characters. An unmatched task keeps its original wording. Check ambiguous choices and use a named shortcut to override them.

## Run a request in Codex

Install and enable the matching plugin in a signed-in Codex CLI. From a trusted project, use the absolute path to the launcher or run this example from the checkout.

~~~sh
python3 -B "$router" --run "Check the chart labels. Is 12 of 20 equal to 80 percent?"
~~~

This sends the request to Codex and uses your allowance. The launcher requests an ephemeral read-only session with web search and subagents disabled. Existing host permissions and connections still matter. Keep secrets out of requests. Omit the task argument to read from standard input.

The CLI should report Scientific Visualization and correct the percentage to 60%. This shortcut applies only to requests passed through the launcher. Ordinary app chats still use the host picker.
