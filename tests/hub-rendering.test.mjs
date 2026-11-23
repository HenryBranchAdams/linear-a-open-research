import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';

// Exercise the public reader with adversarial archival text without adding that
// text to the real research corpus or altering any source evidence.
function reader(files = {}) {
  const context = vm.createContext({
    FILES: files, URL, URLSearchParams, encodeURIComponent,
    esc: value => String(value ?? '').replace(/[&<>"']/g, character => ({
      '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;',
    })[character]),
  });
  vm.runInContext(fs.readFileSync(new URL('../src/hub.js', import.meta.url), 'utf8'), context);
  return context;
}

test('archival Markdown remains inert text except for safe formatted markup and links', () => {
  const context = reader();
  const markdown = [
    '# Original source',
    '<img src=x onerror="alert(1)"><script>alert(2)</script><iframe src="https://example.test"></iframe>',
    '[Unsafe](javascript:alert(3)) [Also unsafe](data:text/html,test) [Network relative](//example.test)',
    '[Cited source](https://example.test/article?a=1&b=2)',
    '```html', '<script>alert(4)</script>', '```',
    '| Claim | Scope |', '|---|---|', '| **Conditional** | *Same unit* |',
  ].join('\n');
  const html = context.renderResearchMarkdown(markdown, 'research/test/REPORT.md');
  assert.doesNotMatch(html, /<(?:script|img|iframe)\b|href="(?:javascript:|data:|\/\/)/i);
  assert.match(html, /&lt;script&gt;alert\(2\)&lt;\/script&gt;/);
  assert.match(html, /<pre><code>&lt;script&gt;alert\(4\)&lt;\/script&gt;<\/code><\/pre>/);
  assert.match(html, /href="https:\/\/example\.test\/article\?a=1&amp;b=2"/);
  assert.match(html, /<table>/);
  assert.match(html, /<strong>Conditional<\/strong>/);
});

test('report-relative links resolve only to published files or known public routes', () => {
  const context = reader({'research/test/evidence.json': '{}'});
  const html = context.renderResearchMarkdown(
    '[Evidence](evidence.json#details) [Missing](restricted.pdf) [Current research](/research)',
    'research/test/REPORT.md',
  );
  assert.match(html, /href="\/record\?path=research%2Ftest%2Fevidence\.json#details"/);
  assert.match(html, /href="\/research"/);
  assert.doesNotMatch(html, /href="[^"]*restricted\.pdf/);
  assert.equal(context.markdownTarget('file:///private/file', 'research/test/REPORT.md'), null);
  assert.equal(context.markdownTarget('../../constructor', 'research/test/REPORT.md'), null);
});

test('reader rejects paths outside the public file index and labels historical reports', () => {
  const path = 'research/campaigns/iterations/044/REPORT.md';
  const context = reader({[path]: '# Original assessment\nThe original report remains unchanged.'});
  for (const missing of ['../../.env', '/etc/passwd', '__proto__', 'constructor', 'toString']) {
    assert.equal(context.hubRecord(missing), null, missing);
  }
  const html = context.hubRecord(path);
  assert.match(html, /Historical research record/);
  assert.match(html, /Download raw file/);
  assert.match(html, /The original report remains unchanged/);
});

test('numeric sign identifiers survive Markdown emphasis without changing the inscription text', () => {
  const context = reader();
  const html = context.renderResearchMarkdown(
    'DA-SI-*118 and KU-*79-NI remain sign sequences. *Same unit* is a condition, and **conditional** is not deciphered.',
    'research/test/REPORT.md',
  );
  assert.match(html, /DA-SI-\*118 and KU-\*79-NI/);
  assert.doesNotMatch(html, /<em>118|118 and KU-<\/em>/);
  assert.match(html, /<em>Same unit<\/em>/);
  assert.match(html, /<strong>conditional<\/strong>/);
});
