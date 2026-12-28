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

## Design references

[OudexSA/skillveriq](https://github.com/OudexSA/skillveriq/tree/ebab8dfbbe4e87301de900e1ba87124b986e1488)

[Workflow instructions](SKILL.md)
