#!/usr/bin/env python3
"""Fetch immutable, checksum-pinned distribution upgrade fixtures."""
import argparse
import hashlib
import io
from pathlib import Path
import tarfile
import urllib.request

URL = ('https://github.com/charlysound/UFXPlus-Linux/releases/download/'
       'v0.1.0-alpha.7%2Bdante.1/'
       'ufxplus-linux-suite_0.1.0-alpha.7%2Bdante.1_fedora44_x86_64.tar.gz')
SHA256 = 'a016cd60c209d86cf7321c7e1f7d7d9c1f53c216d5b0886dcfc18449bfbe7e1e'
MINT_URL = ('https://github.com/charlysound/UFXPlus-Linux/releases/download/'
            'v0.1.0-alpha.7%2Bdante.1/'
            'ufxplus-linux-suite_0.1.0-alpha.7%2Bdante.1_amd64.tar.gz')
MINT_SHA256 = '49e312b992f0a3ab2fd36f817af7d504e8fb0a9d74b78f75be958008133324a9'


def verified_bytes(archive, url, digest):
    data = archive.read_bytes() if archive else urllib.request.urlopen(url, timeout=90).read()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError('Previous release checksum differs')
    return data


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    parser.add_argument('--target', choices=('fedora', 'mint'), default='fedora')
    parser.add_argument('--archive', type=Path, help='Reuse a local published archive; the same pinned checksum is required')
    args = parser.parse_args()
    directory = args.directory; directory.mkdir(exist_ok=False)
    url, digest, extension = ((MINT_URL, MINT_SHA256, '.deb') if args.target == 'mint'
                              else (URL, SHA256, '.rpm'))
    try:
        data = verified_bytes(args.archive, url, digest)
    except ValueError as error:
        raise SystemExit(str(error)) from error
    with tarfile.open(fileobj=io.BytesIO(data)) as archive:
        packages = [m for m in archive.getmembers() if m.name.startswith('ufxplus-linux-suite/packages/') and m.name.endswith(extension)]
        if len(packages) != 3:
            raise SystemExit('Expected three baseline packages')
        for member in packages:
            if not member.isfile() or Path(member.name).name in ('', '.', '..'):
                raise SystemExit('Unsafe baseline member')
            (directory/Path(member.name).name).write_bytes(archive.extractfile(member).read())
    print('Verified '+args.target+' upgrade baseline: '+digest)
