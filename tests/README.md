# Offline checks

Run from the repository root with Python 3.11 or 3.12 and Git. Install the [test dependencies](requirements.txt) into an isolated environment once. The checks use temporary files and simulated provider responses. They require no account or API key.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r tests/requirements.txt
.venv/bin/python -B tests/check_repository.py
.venv/bin/python -B tests/structural.py
.venv/bin/python -B -m unittest discover -s tests
```

## GitHub Actions

[CI](../.github/workflows/ci.yml) runs the commands above on Python 3.11 and 3.12 for branch pushes, pull requests to `main` and manual runs. [Open Actions](https://github.com/demirakbal/Demir-bot/actions/workflows/ci.yml) and expand the failed step to see the affected file, example or test.

[Repository checks](check_repository.py) use the Git checkout to check internal links, artwork, manifest consistency, overlapping skill descriptions and each catalogue prompt against the offline launcher. They flag common private filenames, home paths and credential patterns without printing matched values. Run them before pushing to catch mistakes locally. They cannot detect every secret or prevent an upload.

[Package inspection](structural.py) compares the [skill inventory](inventory.json) with the plugin, checks manifest fields and routes, and resolves local links. The [installation scenarios](test_installation_lifecycle.py) compare synthetic directory trees. See the [installation guide](../docs/installation.md) to check a real client.

## Evaluation

[free_runner.py](free_runner.py) prepares text prompts and keeps grading criteria in a separate file. It never submits prompts or calls a provider. The default set combines 30 [skill cases](fixtures/core-cases.json) with 39 [workflow cases](fixtures/a2-cases.json). The optional [manual set](fixtures/manual-cases.json) contains 16 B086 scenarios. Both use the current plugin instructions. The [five migration cases](fixtures/compatibility-cases.json) cover older shortcuts separately.

```sh
work=$(mktemp -d)
python3 -B tests/free_runner.py prepare "$work/main" --model offline-preview
python3 -B tests/free_runner.py packet "$work/main" CORE-001
python3 -B tests/free_runner.py prepare "$work/manual" --model offline-preview --manual
python3 -B tests/free_runner.py packet "$work/manual" B086-001
```

For a real review, replace `offline-preview` with the selected model name before preparation. Keep the output outside the checkout. Supply only one subject packet to a fresh session. Withhold `reviewer.json` and other responses. Record whether tool isolation was actually available. These exercises assess responses to supplied instructions. They cannot establish automatic skill selection in a chat.

Use `record` to import one answer, `grade` to assess it against the separate criteria and `report` to summarise outcomes. Run each command with `--help` for its arguments. The runner records source hashes and checks packet hashes before accepting a response. Keep earlier runs separate when the sources change.
