"""Build an installable ZIP from the explicit distribution list. Python 3.10+."""
import argparse
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "corechestra"
VERSION = "0.3.0"
FILES = (
    "LICENSE",
    "SKILL.md",
    "agents/openai.yaml",
    "assets/HANDOFF.template.md",
    "references/continuity.md",
    "references/delegation.md",
    "references/monitoring.md",
    "references/verification.md",
    "scripts/context_monitor.py",
)


def build(directory):
    payload = {}
    for name in FILES:
        source = SKILL / name
        if source.resolve() != source or not source.is_file():
            raise ValueError(f"Missing or linked distribution file: {name}")
        payload[name] = source.read_bytes().replace(b"\r\n", b"\n")

    if payload["LICENSE"] != (ROOT / "LICENSE").read_bytes().replace(b"\r\n", b"\n"):
        raise ValueError("License copies differ")
    if (f'version: "{VERSION}"' not in payload["SKILL.md"].decode()
            or f'"version": "{VERSION}"' not in payload["scripts/context_monitor.py"].decode()):
        raise ValueError("Version mismatch")

    directory.mkdir(parents=True, exist_ok=True)
    archive = directory / f"CoreChestra-v{VERSION}.zip"
    checksum = archive.with_suffix(".zip.sha256")
    if any(path.is_symlink() for path in (archive, checksum)):
        raise ValueError("Linked output file")
    with ZipFile(archive, "w") as bundle:
        for name, data in payload.items():
            # Stable paths, timestamps and permissions across machines.
            entry = ZipInfo("corechestra/" + name)
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            bundle.writestr(entry, data)
    digest = sha256(archive.read_bytes()).hexdigest()
    checksum.write_bytes(f"{digest}  {archive.name}\n".encode("ascii"))
    return archive, checksum


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "dist")
    for asset in build(parser.parse_args().out):
        print(asset.name)
