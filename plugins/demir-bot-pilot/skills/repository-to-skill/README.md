# Repository to skill

Verify a proposed guide against a specific Git revision before adopting it.

## Does the example use a real command?

> This parser accepts --format but a tutorial recommends --output. Check which flag is supported. Do not install anything.

## Try the local example

Run from this skill directory with Python 3.11 or later and Git. Supply your own reviewed contract.

```sh
python3 -B tools/verify.py /path/to/checkout /path/to/reviewed-contract.json
```

The verifier requires a matching revision and exact source evidence for each command token. It rejects an invented flag and requests a new review after the repository changes.

## Using your own material

This command is a template. Start from [contract.json](examples/contract.json). Replace the revision with the full reviewed Git commit, then fill in the command, tracked file and exact declaration lines. The helper reads committed blobs and never runs the example. Independently review semantics, permissions and provenance before installing a guide.

## Generate a draft from a command-line tool

Choose a trusted local Git checkout. Use a fresh directory outside any skill discovery path.

~~~sh
out=$(mktemp -d)
python3 -B tools/generate.py /path/to/checkout "$out/review" --name export-guide --entry cli.py
python3 -B tools/verify.py /path/to/checkout "$out/review/generated.json"
~~~

The generator reads the committed Python source at HEAD without importing it. Omit `--entry` to find a single parser in a small repository. It handles literal argparse flags and choices. For positional arguments, subcommands, dynamic definitions or other languages, use the manual review above.

Read `adoption.md` and `SKILL.md.draft`. The verifier regenerates the source contract and checks the adjacent draft for edits. This checks consistency with the commit. It cannot certify runtime behavior or permission to redistribute. Review the real command, dependencies, license and data handling before adopting any draft.

## Choose this workflow

Use this for a repeatable task grounded in a repository revision. For a one-off explanation of a command or design choice, try [documentation and decision records](../documentation-and-adrs/SKILL.md).

Use `$demir-bot-pilot:repository-to-skill` to select it directly in a compatible Codex client. You can also [preview the local route](../demir-bot/references/automatic-selection.md).

## Design references

[OudexSA/skillveriq](https://github.com/OudexSA/skillveriq/tree/ebab8dfbbe4e87301de900e1ba87124b986e1488)

[Workflow instructions](SKILL.md)
