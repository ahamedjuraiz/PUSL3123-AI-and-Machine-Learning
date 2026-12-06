"""B1 regression tests: fail closed and retain partial synthetic evidence."""
import io
import json
import tarfile
from pathlib import Path

import pytest
from src import e3_experiment as e3

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize('mode', ['train', 'evaluate'])
def test_execution_locked(tmp_path, mode, monkeypatch):
    from src import e3_schedule as schedule
    monkeypatch.setattr(schedule,'FORMAL_RELEASED',False)
    output = tmp_path / 'run'
    with pytest.raises(ValueError, match='locked'):
        e3.execute(ROOT, output, mode=mode, source_commit='a'*40)
    assert not output.exists()


def test_unknown_condition(tmp_path):
    with pytest.raises(ValueError, match='Unknown'):
        e3.run_one('E3-BASE', 42, None, None, 2, 8, tmp_path/'run', {})
    assert not (tmp_path/'run').exists()


def fake_archive(path, duplicate=False):
    names = [f'cifar-10-batches-py/data_batch_{i}' for i in range(1, 6)]
    names += ['cifar-10-batches-py/batches.meta', 'cifar-10-batches-py/test_batch']
    if duplicate:
        names.append(names[0])
    with tarfile.open(path, 'w:gz') as archive:
        for name in names:
            entry = tarfile.TarInfo(name)
            entry.size = 3
            archive.addfile(entry, io.BytesIO(b'abc'))


def test_training_archive_allowlist(tmp_path, monkeypatch):
    archive = tmp_path/'synthetic.tar.gz'
    fake_archive(archive)
    output = tmp_path/'data'
    # Only a fixture checksum is substituted, not the production constant.
    monkeypatch.setattr(e3, 'ARCHIVE_SHA', e3.digest_file(archive))
    e3.extract_training(archive, output)
    assert len(list(p for p in output.rglob('*') if p.is_file())) == 6
    assert not list(output.rglob('test_batch'))


def test_archive_wrong_digest(tmp_path):
    archive = tmp_path/'synthetic.tar.gz'
    fake_archive(archive)
    with pytest.raises(ValueError, match='SHA-256'):
        e3.extract_training(archive, tmp_path/'data')
    assert not (tmp_path/'data').exists()


def test_archive_duplicate_member(tmp_path, monkeypatch):
    archive = tmp_path/'synthetic.tar.gz'
    fake_archive(archive, duplicate=True)
    monkeypatch.setattr(e3, 'ARCHIVE_SHA', e3.digest_file(archive))
    with pytest.raises(ValueError, match='inventory'):
        e3.extract_training(archive, tmp_path/'data')
    assert not list((tmp_path/'data').rglob('data_batch_1'))


def test_partial_run_evidence(tmp_path, monkeypatch):
    real = e3.run_one
    def fail_second(condition, *args, **kwargs):
        if condition == 'E3-AUG':
            raise RuntimeError('Injected synthetic failure')
        return real(condition, *args, **kwargs)
    monkeypatch.setattr(e3, 'run_one', fail_second)
    output = tmp_path/'partial'
    with pytest.raises(RuntimeError, match='Injected'):
        e3.execute(ROOT, output)
    progress = json.loads((output/'progress.json').read_text())
    assert len(progress['completed_runs']) == 1
    assert progress['active_run']['condition'] == 'E3-AUG'
    assert (output/'E3-DROPOUT/42/epoch_rows.json').is_file()
    assert (output/'E3-DROPOUT/42/selected.pt').is_file()
    assert not (output/'run_summary.json').exists()
    assert json.loads((output/'failure.json').read_text())['completed_runs'] == 1
    assert e3.manifest(output) == json.loads((output/'sha256_manifest.json').read_text())
    with pytest.raises(FileExistsError):
        e3.execute(ROOT, output)
