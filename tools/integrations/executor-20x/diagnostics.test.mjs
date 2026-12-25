import test from 'node:test';
import assert from 'node:assert/strict';
import { sanitizeDiagnostic, failureDiagnostic } from './diagnostics.mjs';

test('failure text redacts credentials and URLs but retains useful status and request ID', () => {
  const text = 'HTTP 503 request_id=req_12345678 https://example.test/?token=hidden-value ' +
    'Bearer fake-bearer "access_token":"fake-token" password=bad-pass x-api-key=fake-key ' +
    'demo@example.test sk-test-secret ghp_fakeSecret eyJhbGciOiJub25lIn0.eyJhIjoxfQ.signature';
  const output = sanitizeDiagnostic(text);
  for (const hidden of ['example.test', 'hidden-value', 'fake-bearer', 'fake-token', 'bad-pass', 'fake-key',
    'sk-test-secret', 'ghp_fakeSecret', 'eyJhbGciOiJub25lIn0']) assert.equal(output.includes(hidden), false);
  const diagnostic = failureDiagnostic({ type: 'turn.failed', error: { message: text, code: 'server_error' } });
  assert.equal(diagnostic.httpStatus, '503');
  assert.equal(diagnostic.requestId, 'req_12345678');
  assert.equal(diagnostic.errorCode, 'server_error');
});

test('bounded output and multiline keys are safe; arbitrary error codes are omitted', () => {
  assert.equal(sanitizeDiagnostic('-----BEGIN PRIVATE KEY-----\nabc\n-----END PRIVATE KEY-----').includes('abc'), false);
  assert.ok(sanitizeDiagnostic('normal '.repeat(1000)).length <= 2400);
  assert.equal(failureDiagnostic({ error: { code: 'secret value with spaces' } }).errorCode, null);
});
