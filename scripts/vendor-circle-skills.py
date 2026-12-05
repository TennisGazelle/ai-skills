#!/usr/bin/env python3
"""Refresh the documented Circle skills from a reviewed submodule commit."""

from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent.parent
UPSTREAM = ROOT / "lib" / "circle"
PREFIX = "plugins/circle/skills/"
SKILLS = (
    "accept-agent-payments",
    "bridge-tokens",
    "use-arc",
    "use-circle-wallets",
    "use-developer-controlled-wallets",
    "use-gateway",
    "use-modular-wallets",
    "use-smart-contract-platform",
    "use-user-controlled-wallets",
)


def git(*args: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(UPSTREAM), *args])


def main() -> None:
    if not (UPSTREAM / ".git").exists():
        raise SystemExit("Initialize lib/circle: git submodule update --init lib/circle")

    commit = git("rev-parse", "HEAD").decode().strip()
    paths = [f"{PREFIX}{name}" for name in SKILLS]
    files = {}
    for entry in git("ls-tree", "-rz", commit, "--", "LICENSE", *paths).split(b"\0"):
        if not entry:
            continue
        meta, name = entry.decode("utf-8").split("\t", 1)
        mode, kind, object_id = meta.split(" ")
        if (mode, kind) != ("100644", "blob") or not (
            name == "LICENSE" or (name.startswith(PREFIX) and name.endswith(".md"))
        ):
            raise SystemExit(f"Review unexpected Circle upstream file: {name}")
        dest = ("third-party/circle/LICENSE" if name == "LICENSE"
                else name.replace(PREFIX, "skills/", 1))
        files[ROOT / dest] = git("cat-file", "blob", object_id)

    for name in SKILLS:
        skill = ROOT / "skills" / name
        if skill / "SKILL.md" not in files:
            raise SystemExit(f"Circle upstream no longer has {name}; review the allowlist")
        stale = {p for p in skill.rglob("*") if p.is_file() and p not in files}
        if stale:
            raise SystemExit(f"Review removed upstream files before refreshing {name}")

    if ROOT / "third-party/circle/LICENSE" not in files:
        raise SystemExit("Expected the Circle upstream license")

    provenance = (
        "# Circle skills provenance\n\n"
        f"Source: [circlefin/skills at `{commit}`](https://github.com/circlefin/skills/tree/{commit}).\n\n"
        "The following skills and their reference files are copied without changes.\n"
        "See [LICENSE](LICENSE) for Apache 2.0 terms.\n\n"
        + "".join(f"- `{name}`\n" for name in SKILLS)
    )
    files[ROOT / "third-party/circle/UPSTREAM.md"] = provenance.encode()
    for path, payload in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(payload)


if __name__ == "__main__":
    main()
