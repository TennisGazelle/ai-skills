# lib/

Upstream skill sources tracked as **git submodules**. Canonical copies for agents live in [`../skills/`](../skills/) — we vendor (copy) meaningful skill content there rather than symlinking into `lib/`.

| Submodule | Upstream | Vendored into |
|-----------|----------|---------------|
| [`ponytail/`](ponytail/) | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `skills/ponytail*`, plus `skills/ponytail/references/platform-native.md` |
| [`circle/`](circle/) | [circlefin/skills](https://github.com/circlefin/skills) | Nine skills from the [Circle Docs list](https://developers.circle.com/ai/skills); see [license and pin](../third-party/circle/UPSTREAM.md). |

Circle's docs call the bridge skill `bridge-stablecoin`; the current upstream
directory is `bridge-tokens`. The remaining upstream CLI and wallet-ops skills
are not in this curated import and can be reviewed separately.

Vendoring does not install Circle's CLI or MCP server, set up credentials,
accept terms, or authorize payments. Start wallet and x402 experiments on testnet;
obtain separate approval before any mainnet funding, signature, or payment.

## Update

From the repo root, run submodule branch parity and re-vendor:

```bash
./scripts/submod-parity.sh
```

Or invoke the `submod-parity` skill. That checks out each submodule’s branch matching the parent branch (with `master`↔`main` alias), re-copies mapped skill trees into `skills/`, and refreshes `CATALOG.md`.

To refresh only Circle after checking out a reviewed commit in `lib/circle`:
run `python3 scripts/vendor-circle-skills.py` and
`python3 scripts/sync-catalog.py`, then review the submodule pin and vendored diff.

## Clone

```bash
git clone --recurse-submodules <url>
# or after a plain clone:
git submodule update --init --recursive
```
