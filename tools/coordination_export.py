#!/usr/bin/env python3
"""Export the verified monitor runtime for a native consumer; no parallel maintenance source."""
import argparse
from pathlib import Path
import os
import shutil
import sys

sys.dont_write_bytecode = True
import methods

FILES = ('work-coordination.mjs', 'read-work-receipt.mjs', 'LICENSE')


def export(package, output):
    package, output = Path(package).resolve(), Path(output).absolute()
    release = methods.verify(package)
    if output.exists():
        raise methods.ReleaseError('Output must be a new immutable runtime version directory')
    output.parent.mkdir(parents=True, exist_ok=True)
    staging = methods.package_staging(output.parent, '.coordination-')
    try:
        files = {}
        for name in FILES:
            rel = 'tools/coordination/' + name
            if rel not in release['files']:
                raise methods.ReleaseError('Release has no coordination runtime: ' + rel)
            data = (package / rel).read_bytes()
            (staging / name).write_bytes(data)
            files[name] = methods.sha(data)
        manifest = {'schema': 'team-coordination-runtime/v1', 'version': release['version'],
                    'source_package_sha256': methods.sha((package / 'release.json').read_bytes()),
                    'source': 'teambuddy/tools/coordination', 'files': files}
        (staging / 'runtime.json').write_bytes(methods.encoded(manifest))
        os.replace(staging, output)
        return manifest
    finally:
        if staging.exists():
            shutil.rmtree(staging)  # Only the freshly created, fixed staging directory.


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--package', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    try:
        print(methods.encoded(export(args.package, args.output)).decode(), end='')
    except (OSError, ValueError, KeyError, methods.ReleaseError) as error:
        print(str(error), file=sys.stderr); return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
