import test from 'node:test';
import assert from 'node:assert/strict';
import { createSceneSeek } from '../rb-web-design/assets/scene-seek.mjs';

class Video extends EventTarget {
  readyState = 1;
  duration = 6;
  seeking = false;
  writes = [];
  pos = 0;
  set currentTime(t) { this.writes.push(t); this.pos = t; this.seeking = true; }
  get currentTime() { return this.pos; }
  done() { this.seeking = false; this.dispatchEvent(new Event('seeked')); }
}

test('latest position wins under fast scroll and reverse', () => {
  const media = new Video();
  const run = createSceneSeek(media);
  run.setProgress(0.5);
  run.setProgress(0.8);
  run.setProgress(0.2);
  assert.deepEqual(media.writes, [3]);
  media.done();
  assert.ok(Math.abs(media.writes[1] - 1.2) < 0.001);
  media.done();
  run.setProgress(12);
  assert.ok(media.writes.at(-1) < media.duration);
  run.dispose();
});
test('offscreen and metadata gates defer writes and dispose stops work', () => {
  const media = new Video();
  media.readyState = 0;
  const run = createSceneSeek(media);
  run.setProgress(0.6);
  run.setVisible(false);
  media.readyState = 1;
  media.dispatchEvent(new Event('loadedmetadata'));
  assert.equal(media.writes.length, 0);
  run.setVisible(true);
  assert.equal(media.writes.length, 1);
  run.dispose();
  media.done();
  run.setProgress(0.8);
  assert.equal(media.writes.length, 1);
});
test('reduced motion and media failure fall back once', () => {
  let reports = [];
  const a = new Video();
  const run = createSceneSeek(a, { reducedMotion: { matches: true }, onFallback: r => reports.push(r) });
  run.setProgress(0.5);
  a.dispatchEvent(new Event('error'));
  assert.deepEqual(reports, ['motion-disabled']);
  assert.deepEqual(a.writes, []);
  run.dispose();
  const b = new Video();
  const second = createSceneSeek(b, { onFallback: r => reports.push(r) });
  b.dispatchEvent(new Event('error'));
  b.dispatchEvent(new Event('error'));
  assert.deepEqual(reports, ['motion-disabled', 'media-error']);
  second.dispose();
});
test('a stalled seek falls back instead of keeping scrubbing broken', async () => {
  const media = new Video();
  let resolve;
  const fallback = new Promise(done => { resolve = done; });
  const run = createSceneSeek(media, { timeoutMs: 10, onFallback: resolve });
  run.setProgress(0.4);
  assert.equal(await fallback, 'seek-timeout');
  run.dispose();
});

test('an error reported before initialisation falls back once', () => {
  const media = new Video();
  media.error = { code: 3 };
  const calls = [];
  const run = createSceneSeek(media, { onFallback: reason => calls.push(reason) });
  run.setProgress(0.7);
  media.dispatchEvent(new Event('error'));
  assert.deepEqual(calls, ['media-error']);
  assert.deepEqual(media.writes, []);
  run.dispose();
});
