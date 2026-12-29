# Demonstration-based development

Translate a recorded interaction into requirements, exceptions and accessible alternatives.

## Which part of the demo should become a feature?

> In the recording someone taps Save twice because feedback is slow. Specify the intended behavior. Review only.

## Try the local example

Run from this skill directory with Python 3.11 or later. The included example uses synthetic data.

```sh
python3 -B tools/check_spec.py examples/flow.json
```

R1 passes the structural check. It requires a single save, preserves edits on failure and offers a keyboard interaction. The second tap stays a workaround.

## Using your own material

In a copy of the JSON, change the requirement source to clip2. The checker rejects that inference without an approved exception. Use your own design and inspect the recording separately. This tool validates the written flow.

## Choose this workflow

Use this to turn observed behaviour into a feature brief. For a recording of something that went wrong, use [visual debugging](../visual-debugging/README.md).

Use `$demir-bot-pilot:demonstration-development` to select it directly in a compatible Codex client. You can also [preview the local route](../demir-bot/references/automatic-selection.md).

## Design references

[Fable-Forge/show2build](https://github.com/Fable-Forge/show2build/tree/31d9ae7a0f77ee29930e92e9e58a23f3144d8cf8)

[Workflow instructions](SKILL.md)
