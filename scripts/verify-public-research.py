"""Verify the public research projection and its declared reproducible outputs.

This deliberately does not claim the complete snapshot's nested-archive checks,
source autopsies, assays, material identification or ancient semantic validation.
"""
from pathlib import Path
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / 'research/campaigns'
manifest = json.loads((RESEARCH / 'PUBLISHED_FILES.json').read_text())
assert manifest['research_through'] == '048'
expected = {entry['path'] for entry in manifest['files']}
actual = {p.relative_to(RESEARCH).as_posix() for p in RESEARCH.rglob('*') if p.is_file()}
assert actual == expected | {'PUBLISHED_FILES.json', 'PUBLIC_RELEASE.md'}, 'Unexpected public projection membership'
for entry in manifest['files']:
    data = (RESEARCH / entry['path']).read_bytes()
    assert len(data) == entry['size_bytes'], entry['path']
    assert hashlib.sha256(data).hexdigest() == entry['sha256'], entry['path']
    assert not re.search(rb'libfile_|oai-library://|library_file_id', data), entry['path']

# Every relative link in the newly authored current packet must resolve in the
# release. Original archival documents keep their historical relative links.
for filename in ['CURRENT_STATE.md', 'START_HERE.md', 'research/current/CURRENT_RESEARCH_BASELINE.md',
                 'research/current/CURRENT_RESEARCH_BRIEF.md', 'research/current/SOURCE_GUIDE.md']:
    file = ROOT / filename
    for target in re.findall(r'\]\(([^)]+)\)', file.read_text()):
        if re.match(r'[a-z]+:|#|/', target):
            continue
        assert (file.parent / target.split('#')[0]).exists(), (filename, target)

def run_json(script):
    result = subprocess.run([sys.executable, str(script)], check=True, capture_output=True, text=True)
    return json.loads(result.stdout)

assert run_json(RESEARCH / 'iterations/043/analysis/check_join.py') == json.loads(
    (RESEARCH / 'iterations/043/analysis/result.json').read_text()), 'C043 eligibility output changed'
assert run_json(RESEARCH / 'iterations/044/analysis/extract_target.py') == json.loads(
    (RESEARCH / 'iterations/044/analysis/target_index_result.json').read_text()), 'C044 index output changed'

# C042 writes outputs; run it in an isolated copy so published evidence bytes
# and their manifest remain untouched even if its implementation changes.
analysis = RESEARCH / 'iterations/042/analysis'
with tempfile.TemporaryDirectory(prefix='linear-a-c042-') as temporary:
    copied = Path(temporary) / 'analysis'
    shutil.copytree(analysis, copied)
    subprocess.run([sys.executable, str(copied / 'capacity_comparison.py')], check=True, capture_output=True, text=True)
    for name in ['capacity_results.json', 'capacity_results.csv']:
        assert (copied / name).read_bytes() == (analysis / name).read_bytes(), 'C042 output changed: ' + name

# C045's two independent, source-free audits write their retained result files.
# Copy only each required project-authored audit packet, then compare outputs.
for folder, script, output in [
    ('fractions', 'fraction_constraint_audit.py', 'fraction_constraint_results.json'),
    ('corpus', 'audit_erasures.py', 'erasure_sensitivity_results.json'),
]:
    original = RESEARCH / 'iterations/045' / folder
    with tempfile.TemporaryDirectory(prefix='linear-a-c045-') as temporary:
        copied = Path(temporary) / folder
        shutil.copytree(original, copied)
        subprocess.run([sys.executable, '-B', str(copied / script)], check=True, capture_output=True, text=True)
        assert json.loads((copied / output).read_text()) == json.loads((original / output).read_text()), 'C045 output changed: ' + output

# C046's original runner already writes into temporary directories and checks
# exact bytes for all four computational tracks, without acquiring sources.
c046 = run_json(RESEARCH / 'iterations/046/reproduce_all.py')
assert c046 == json.loads((RESEARCH / 'iterations/046/REPRODUCTION_CHECK.json').read_text()), 'C046 output changed'

# C047's full historical recipe also re-screens excluded third-party HTML and
# checks source images. Reproduce the complete public analysis and its declared
# model comparisons here; do not pretend this recreates the excluded captures.
c047 = RESEARCH / 'iterations/047'
with tempfile.TemporaryDirectory(prefix='linear-a-c047-public-') as temporary:
    temp = Path(temporary)
    analysis_output = temp / 'analysis-results'
    result = subprocess.run([sys.executable, '-B', str(c047 / 'analysis/run_analysis.py'), '--output', str(analysis_output)],
                            check=True, capture_output=True, text=True)
    summary = json.loads(result.stdout)
    assert summary['passed'] and summary['check_count'] == 21, 'C047 analysis gates failed'
    for generated in analysis_output.rglob('*.json'):
        relative = generated.relative_to(analysis_output)
        if relative.as_posix() == 'reproduction_logs.json':
            continue
        assert json.loads(generated.read_text()) == json.loads((c047 / 'analysis' / relative).read_text()), 'C047 output changed: ' + str(relative)
    comparanda = temp / 'comparanda'
    shutil.copytree(c047 / 'comparanda', comparanda)
    for script, output in [('run_comparator_test.py', 'comparator_results.json'),
                           ('run_challenge_constraints.py', 'independent_challenge_constraints.json')]:
        subprocess.run([sys.executable, '-B', str(comparanda / script)], check=True, capture_output=True, text=True)
        assert json.loads((comparanda / 'results' / output).read_text()) == json.loads((c047 / 'comparanda/results' / output).read_text()), 'C047 comparator changed: ' + output
assert run_json(c047 / 'roundels/roundel_model_test.py') == json.loads((c047 / 'roundels/roundel_model_results.json').read_text()), 'C047 roundel model changed'
ledger = json.loads((c047 / 'OMISSION_EVIDENCE_LEDGER.json').read_text())
assert len(ledger['opportunities']) == 90 and len(ledger['objects']) == 36
assert not any(row['administrative_status_identified'] for row in ledger['opportunities']), 'C047 status was promoted'

# C048's scripts emit JSON only. The optional frozen-corpus argument also checks
# the source digest, complete ME-ZA census and selected tokens without editing.
c048 = RESEARCH / 'iterations/048/analysis'
assert run_json(c048 / 'check.py') == json.loads((c048 / 'results.json').read_text()), 'C048 arithmetic changed'
overlay = subprocess.run([sys.executable, '-B', str(c048 / 'check_overlay.py'),
                          str(c047 / 'analysis/inputs/discovery_snapshot.json')],
                         check=True, capture_output=True, text=True)
assert json.loads(overlay.stdout) == json.loads((c048 / 'overlays.json').read_text()), 'C048 overlay changed'

print(json.dumps({'status': 'passed', 'research_through': '048',
                  'published_files_checked': len(expected), 'relative_links': 'passed',
                  'reproduced': ['C042 capacity JSON/CSV (nine reading branches)', 'C043 eligibility JSON', 'C044 literal-index JSON',
                                 'C045 restricted fraction and erasure audits', 'C046 four computational tracks',
                                 'C047 21-check omission analysis, roundel rivals and comparator constraints',
                                 'C048 subset, allocation, roster and reading-overlay calculations'],
                  'source_capture_scope': 'Excluded scholarly HTML, plates and museum mesh were not re-acquired or re-inspected by this public check.',
                  'scope': 'Integrity and reproducible outputs; no ancient-meaning validation.'}, indent=2))
