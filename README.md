# Setup FastSpice

Run LTspice-compatible circuit netlists in GitHub Actions with the
[FastSpice](https://github.com/xuio/fastspice) CLI. A pinned release and SHA-256
checksums keep simulation inputs reproducible. No account or license server required.

## Simulate a directory on every pull request

Save this as `.github/workflows/circuit.yml`. Commit your `.net` or `.cir` files
in `circuits/` with distinct filenames. Use trusted circuit inputs and runners
without secrets. Include directives can reference local files.

```yaml
name: Circuit tests
on: [pull_request]
permissions:
  contents: read
jobs:
  simulate:
    runs-on: ubuntu-24.04
    steps:
      - uses: actions/checkout@v7
      - uses: xuio/setup-fastspice@v1
        with:
          path: circuits
          jobs: 2
```

Omit `path` to install only. Pass one file or a directory (non-recursive).
`jobs` accepts a positive integer, `auto` (default) or `max`. The action exposes
`version` and adds `fastspice` to PATH. It writes logs and waveforms next to
the decks. Use a clean checkout, as earlier outputs can be replaced.

Simulation failures fail the job. For design limits, also check measurements.
Our [test workflow](.github/workflows/test.yml) checks [nominal.net](nominal.net)
against the expected 0.6321 V step response.

## Supported runners

FastSpice 1.0.4 on Linux and Windows x86-64-v3 or arm64, and Apple silicon macOS.
Requires Bash and Python 3.9+ with HTTPS access to GitHub Releases. For a fixed
version, pin the action to the full commit hash of a tested release.

[Simulator](https://github.com/xuio/fastspice) · [Playground](https://xuio.github.io/fastspice/) · [Guide](https://github.com/xuio/fastspice/blob/main/docs/USER-GUIDE.md)
