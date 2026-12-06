"""Committed-source export and verification; does not authorise training."""
import hashlib
import json
import subprocess
import zipfile
from pathlib import Path, PurePosixPath


def sha(data):
    return hashlib.sha256(data).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def inspect_archive(archive):
    with zipfile.ZipFile(archive) as z:
        require(z.testzip() is None, 'Corrupt archive')
        files = {}
        for info in z.infolist():
            name = info.filename.rstrip('/')
            p = PurePosixPath(name)
            require(name and not p.is_absolute() and '..' not in p.parts and '\\' not in name and ':' not in name and p.as_posix() == name, 'Unsafe archive path')
            require((info.external_attr >> 16) & 0o170000 != 0o120000, 'Symlink rejected')
            if not info.is_dir():
                require(name not in files, 'Duplicate archive path')
                files[name] = sha(z.read(info))
        require(len({n.casefold() for n in files}) == len(files), 'Case collision')
        commit = z.comment.decode('ascii')
    require(len(commit)==40 and all(c in '0123456789abcdef' for c in commit), 'Missing Git archive commit')
    return dict(commit=commit, archive_sha256=sha(Path(archive).read_bytes()), files=files)


def export_committed(root, archive, manifest_path):
    """Run locally against a clean Git checkout; independently check archive blobs."""
    root, archive, manifest_path = Path(root).resolve(), Path(archive).resolve(), Path(manifest_path).resolve()
    def git(*args):
        return subprocess.check_output(['git','-C',str(root),*args])
    require(not git('status','--porcelain','--untracked-files=all').strip(), 'Dirty checkout')
    require(not archive.exists() and not manifest_path.exists(), 'Output already exists')
    commit = git('rev-parse','HEAD').decode().strip()
    tree = git('rev-parse','HEAD^{tree}').decode().strip()
    git('-c','core.autocrlf=false','-c','core.eol=lf','archive','--format=zip',f'--output={archive}',commit)
    record = inspect_archive(archive)
    require(record['commit']==commit, 'Archive commit mismatch')
    expected = {}
    for entry in git('ls-tree','-rz',commit).split(b'\0'):
        if not entry: continue
        meta, name = entry.split(b'\t',1)
        mode, kind, oid = meta.decode().split()
        require(kind=='blob' and mode in ('100644','100755'), 'Unsupported Git entry')
        expected[name.decode('utf-8')] = sha(git('cat-file','blob',oid))
    require(expected==record['files'], 'Archive differs from committed blobs')
    record.update(schema=1, tree=tree)
    manifest_path.write_text(json.dumps(record,sort_keys=True,indent=2)+'\n',encoding='utf-8')
    return sha(manifest_path.read_bytes())


def verify_archive(archive, manifest_path, trusted_digest, expected_commit):
    """Trusted digest and commit must come from independent review, not the upload."""
    raw = Path(manifest_path).read_bytes()
    require(sha(raw)==trusted_digest, 'Untrusted provenance manifest')
    record = json.loads(raw)
    require(record.get('schema')==1 and record.get('commit')==expected_commit, 'Commit or schema mismatch')
    observed = inspect_archive(archive)
    require(all(record.get(k)==v for k,v in observed.items()), 'Archive provenance mismatch')
    return record


def verify_extracted(root, record):
    root = Path(root)
    paths = list(root.rglob('*'))
    require(not any(p.is_symlink() for p in paths), 'Extracted symlink')
    observed = {p.relative_to(root).as_posix():sha(p.read_bytes()) for p in paths if p.is_file()}
    require(observed==record['files'], 'Extracted source inventory or bytes mismatch')


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root'); parser.add_argument('archive'); parser.add_argument('manifest')
    args=parser.parse_args()
    print('Manifest SHA-256:',export_committed(args.root,args.archive,args.manifest))
