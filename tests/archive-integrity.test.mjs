import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {spawnSync} from 'node:child_process';
import worker from '../dist/server/index.js';

test('streamed public release is a valid ZIP with source-identical members and no private or restricted files', async t => {
  const root = fileURLToPath(new URL('../', import.meta.url));
  const temporary = fs.mkdtempSync(path.join(os.tmpdir(), 'linear-a-public-release-'));
  t.after(() => fs.rmSync(temporary, {recursive: true, force: true}));
  const response = await worker.fetch(new Request('https://linear-a-open-research.madebyhenry.chatgpt.site/release.zip'), {});
  assert.equal(response.status, 200);
  assert.match(response.headers.get('Content-Type'), /application\/zip/);
  const archive = path.join(temporary, 'release.zip');
  fs.writeFileSync(archive, Buffer.from(await response.arrayBuffer()));
  const verification = spawnSync('python3', ['-c', `
import hashlib,json,sys,zipfile
from pathlib import Path,PurePosixPath
root=Path(sys.argv[2]).resolve()
with zipfile.ZipFile(sys.argv[1]) as archive:
    assert archive.testzip() is None, 'ZIP CRC failure'
    names=archive.namelist()
    assert len(names)==len(set(names)), 'duplicate ZIP member names'
    assert 'CURRENT_STATE.md' in names and 'research/campaigns/iterations/048/REPORT.md' in names
    for name in names:
        member=PurePosixPath(name)
        assert not member.is_absolute() and '..' not in member.parts, name
        assert member.suffix.lower() not in ('.pdf','.zip'), name
        assert not any(part in ('.git','node_modules','.sites-runtime','.wrangler') or part.startswith('.env') for part in member.parts), name
        original=(root/name).resolve()
        assert original.is_relative_to(root) and original.is_file(), name
        assert hashlib.sha256(archive.read(name)).digest()==hashlib.sha256(original.read_bytes()).digest(), 'Source bytes differ: '+name
    campaign=json.loads(archive.read('research/campaigns/PUBLISHED_FILES.json'))
    for entry in campaign['files']:
        name='research/campaigns/'+entry['path']
        assert name in names, 'Missing published campaign file: '+name
        assert hashlib.sha256(archive.read(name)).hexdigest()==entry['sha256'], name
    for entry in campaign['excluded']:
        assert 'research/campaigns/'+entry['path'] not in names, entry['path']
    history=json.loads(archive.read('research/history/RECOVERY_MANIFEST.json'))
    for entry in history['files']:
        name='research/history/'+entry['path']
        assert name in names, 'Missing recovered history file: '+name
        assert hashlib.sha256(archive.read(name)).hexdigest()==entry['sha256'], name
    print(json.dumps({'status':'passed','members':len(names),'campaignFiles':len(campaign['files']),'historicalFiles':len(history['files'])}))
`, archive, root], {encoding: 'utf8', maxBuffer: 1024 * 1024});
  assert.equal(verification.status, 0, verification.stderr || verification.stdout);
  const result = JSON.parse(verification.stdout);
  assert.equal(result.status, 'passed');
  assert.equal(result.campaignFiles, 597);
  assert.equal(result.historicalFiles, 610);
});
