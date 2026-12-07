# Contributing

Thanks for helping. Please read this first; pull requests that don't follow it are closed.

## Before you start

- **Bugs:** open an issue with a minimal script, your OS and your Python version.
- **New features:** open an issue first and wait for a yes before writing code.
- **Security issues:** never public. Use [private reporting](https://github.com/2048p/ceffect/security/advisories/new).

## Rules

1. **Same API as CEF.** Same names, same signatures. No helpers or wrappers on top.
2. **Only bind what is used.** A new binding needs a real use, shown in the issue.
3. **Small pull requests.** One change each, ideally under 150 lines.
4. **Typed.** Every new binding comes with its stub.

## Setup

Needs [uv](https://docs.astral.sh/uv/) and a C++ compiler (Visual Studio Build Tools on Windows, GCC on Linux).

```sh
uv sync --extra dev
uv run python -m examples.cefsimple
```

## Checks

All must pass before review:

```sh
uv run ruff format
uv run ruff check
uvx pyright
```

The tests check that each function the stubs declare is bound and that each example
starts, on the installed CEF:

```sh
uv run python -m cef install
uv run --with pytest pytest tests -v
```

## Pull requests

- Title in the imperative, like the history: `Bind CefCookieManager`, `Fix crash on close`.
- Link the issue: `Closes #12`.
- Say which OS you tested on.
- Pull requests are squash-merged.

## License

By contributing, you agree your work is released under the [MIT License](LICENSE).
