#!/usr/bin/env python3
"""Export the verified backbone review runtime as an immutable native-consumer directory."""
import argparse
import os
from pathlib import Path
import shutil
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.fspath(Path(__file__).resolve().parent))
import methods

FILES = ("review.mjs", "review.d.mts", "LICENSE")
SOURCE = "tools/backbone-review"


def export(package, output):
    package, output = Path(package).resolve(), Path(output).absolute()
    release = methods.verify(package)
    if os.path.lexists(output):
        raise methods.ReleaseError("Output must be a new runtime version directory")
    names = [f"{SOURCE}/{name}" for name in FILES]
    if not all(name in release["files"] for name in names):
        raise methods.ReleaseError("Release does not contain the complete backbone review runtime")
    output.parent.mkdir(parents=True, exist_ok=True)
    staging = methods.package_staging(output.parent, ".backbone-review-")
    try:
        manifest = {"schema": "team-backbone-review-runtime/v1", "version": release["version"],
                    "source": "teambuddy/" + SOURCE,
                    "source_package_sha256": methods.sha((package / "release.json").read_bytes()), "files": {}}
        for path in names:
            data = (package / path).read_bytes()
            sha256 = methods.sha(data)
            if sha256 != release["files"][path]:
                raise methods.ReleaseError("Verified runtime changed during export: " + path)
            name = Path(path).name
            (staging / name).write_bytes(data)
            manifest["files"][name] = sha256
        (staging / "runtime.json").write_bytes(methods.encoded(manifest))
        # An existing successful export is preserved even when another export starts concurrently.
        os.rename(staging, output)
        return manifest
    finally:
        if staging.exists():
            shutil.rmtree(staging)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--package", required=True)
    cli.add_argument("--output", required=True)
    args = cli.parse_args()
    try:
        print(methods.encoded(export(args.package, args.output)).decode("utf-8"), end="")
    except (OSError, ValueError, KeyError, methods.ReleaseError) as error:
        print(str(error), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
