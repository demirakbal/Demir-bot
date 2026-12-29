# Optional GitHub Actions example

[scoped-ci.yml.example](scoped-ci.yml.example) shows how a maintainer could run two synthetic test suites on demand. It lives outside `.github/workflows` and has a disabled job guard. Cloning the repository or installing Demir Bot does not enable CI.

## What the example covers

The job checks out the selected revision with read-only repository access and runs `test_local_tools` and `test_installation_lifecycle`. It has a five-minute timeout. It installs no packages, uses no model credentials and publishes no artifacts. For all 108 offline checks, see the [package test guide](../../plugins/demir-bot-pilot/skills/qa-and-test-evidence/checks/README.md).

## Before enabling a workflow

Review the selected revision, runtime, runner access, log retention and allowed triggers. The example pins [actions/checkout v7.0.1](https://github.com/actions/checkout/releases/tag/v7.0.1) to [its reviewed commit](https://github.com/actions/checkout/blob/3d3c42e5aac5ba805825da76410c181273ba90b1/action.yml). Check that revision against the intended runner and follow [GitHub’s secure use guidance](https://docs.github.com/en/actions/reference/security/secure-use). The local package results do not establish that the GitHub Actions job has run.
