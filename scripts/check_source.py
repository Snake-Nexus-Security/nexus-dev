#!/usr/bin/env python3
"""Read-only source snapshot checks, without executing Nexus Dev."""
from pathlib import Path
import configparser
import hashlib
import subprocess

root = Path(__file__).resolve().parents[1]
count = 0
for line in (root / "SOURCE-SHA256SUMS").read_text().splitlines():
    digest, name = line.split("  ", 1)
    path = root / name
    if not path.resolve().is_relative_to(root) or not path.is_file():
        raise SystemExit(f"FAIL: invalid manifest entry: {name}")
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise SystemExit(f"FAIL: changed source file: {name}")
    count += 1
if count != 39:
    raise SystemExit(f"FAIL: expected 39 supplied files, found {count}")

subprocess.run(["bash", "-n", str(root / "nexus")], check=True)
configs = sorted(root.glob("tests/*/platformio.ini"))
configs += sorted(root.glob("templates/*/platformio.ini"))
env_count = 0
for path in configs:
    config = configparser.ConfigParser(interpolation=None)
    with path.open() as f:
        config.read_file(f)
    environments = [s for s in config.sections() if s.startswith("env:")]
    if not environments:
        raise SystemExit(f"FAIL: no environments: {path.relative_to(root)}")
    for env in environments:
        for key in ("platform", "board", "framework"):
            if not config[env].get(key):
                raise SystemExit(f"FAIL: missing {key} in {path.relative_to(root)}")
        env_count += 1
if len(configs) != 17 or env_count != 18:
    raise SystemExit("FAIL: unexpected configuration or environment count")
print(f"PASS: {count} original files; Bash syntax; {len(configs)} configs, {env_count} environments.")
print("No CLI executed, dependencies installed, firmware built or hardware accessed.")
