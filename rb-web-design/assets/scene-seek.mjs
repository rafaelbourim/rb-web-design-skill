/**
 * Coalesce scroll-driven video seeks. No scrolling, layout or playback policy.
 * Point at a muted, paused video with a poster. Call setProgress() from the
 * scene's existing layout; call dispose() when leaving the scene.
 * onFallback is a one-time instruction to show the already available still.
 */
export function createSceneSeek(video, options = {}) {
  const fps = options.fps ?? 30;
  if (!Number.isFinite(fps) || fps <= 0) throw new RangeError('fps must be positive');
  const reduced = options.reducedMotion ??
    globalThis.matchMedia?.('(prefers-reduced-motion: reduce)');
  const listeners = [];
  let requested = null;
  let pending = false;
  let disposed = false;
  let failed = false;
  let visible = true;
  let timer = null;

  function clearPending() {
    pending = false;
    if (timer !== null) clearTimeout(timer);
    timer = null;
  }
  function fallback(reason) {
    if (disposed || failed) return;
    failed = true;
    clearPending();
    options.onFallback?.(reason);
  }
  function flush() {
    if (disposed || failed || !visible || pending || video.seeking || requested === null) return;
    if (reduced?.matches || options.allowMotion === false) {
      fallback('motion-disabled');
      return;
    }
    const duration = video.duration;
    if (video.readyState < 1 || !Number.isFinite(duration) || duration <= 0) return;
    const lastSafeTime = Math.max(0, duration - 1 / fps);
    const target = Math.min(lastSafeTime, requested * duration);
    if (Math.abs(target - video.currentTime) < 0.5 / fps) return;
    pending = true;
    timer = setTimeout(() => fallback('seek-timeout'), options.timeoutMs ?? 1500);
    try {
      video.currentTime = target;
    } catch {
      fallback('seek-error');
    }
  }
  function listen(target, type, callback) {
    if (!target?.addEventListener) return;
    target.addEventListener(type, callback);
    listeners.push(() => target.removeEventListener(type, callback));
  }
  listen(video, 'loadedmetadata', flush);
  listen(video, 'seeked', () => { clearPending(); flush(); });
  listen(video, 'error', () => fallback('media-error'));
  listen(reduced, 'change', () => { if (reduced.matches) fallback('motion-disabled'); });
  if (video.error) fallback('media-error');
  else if (reduced?.matches || options.allowMotion === false) fallback('motion-disabled');
  return {
    setProgress(value) {
      if (!Number.isFinite(value)) return;
      requested = Math.min(1, Math.max(0, value));
      flush();
    },
    setVisible(value) {
      visible = Boolean(value);
      if (visible) flush();
    },
    dispose() {
      if (disposed) return;
      disposed = true;
      clearPending();
      listeners.forEach(remove => remove());
    },
  };
}
