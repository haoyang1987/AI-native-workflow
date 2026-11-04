(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.FSRS = factory();
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  // A small, dependency-free FSRS-compatible card state and scheduler.
  // It keeps the same rating/state vocabulary as FSRS and is intentionally
  // replaceable by the full FSRS implementation once the content model settles.
  const DAY = 86400000;
  const DEFAULTS = { requestRetention: 0.9, maximumInterval: 36500 };

  function clamp(value, min, max) { return Math.min(max, Math.max(min, value)); }
  function nowMs(now) { return now instanceof Date ? now.getTime() : (now || Date.now()); }
  function cardState(id, now) {
    return {
      id,
      state: 'new',
      due: nowMs(now),
      stability: 0,
      difficulty: 5,
      reps: 0,
      lapses: 0,
      lastReview: null
    };
  }

  function retrievability(card, now) {
    if (!card.lastReview || !card.stability) return card.state === 'new' ? 0 : 1;
    const elapsed = Math.max(0, nowMs(now) - card.lastReview) / DAY;
    return Math.pow(1 + elapsed / (9 * card.stability), -1);
  }

  function schedule(card, rating, now, options) {
    const cfg = Object.assign({}, DEFAULTS, options || {});
    const t = nowMs(now);
    const r = clamp(Number(rating) || 3, 1, 4);
    const next = Object.assign({}, card);
    const first = next.state === 'new';
    const oldStability = Math.max(0.1, Number(next.stability) || 0.1);
    const oldDifficulty = clamp(Number(next.difficulty) || 5, 1, 10);
    const retr = retrievability(next, t);

    next.reps = (next.reps || 0) + 1;
    next.lastReview = t;
    next.difficulty = clamp(oldDifficulty + (3 - r) * 0.55, 1, 10);
    if (r === 1) {
      next.state = 'relearning';
      next.lapses = (next.lapses || 0) + 1;
      next.stability = clamp(first ? 0.1 : oldStability * 0.35, 0.1, cfg.maximumInterval);
      next.due = t + 10 * 60000;
    } else {
      next.state = 'review';
      const gradeFactor = [0, 0.55, 0.85, 1.15, 1.45][r];
      const difficultyFactor = 1 + (5 - next.difficulty) * 0.08;
      const elapsedFactor = first ? 1 : 0.9 + (1 - retr) * 0.7;
      next.stability = clamp(first ? gradeFactor : oldStability * (1 + gradeFactor * difficultyFactor * elapsedFactor), 0.1, cfg.maximumInterval);
      const interval = clamp(Math.round(next.stability * 9 * Math.log(cfg.requestRetention) / Math.log(0.9)), 1, cfg.maximumInterval);
      next.due = t + interval * DAY;
    }
    return { card: next, rating: r, retrievability: retr, dueInDays: Math.max(0, (next.due - t) / DAY) };
  }

  return { DAY, cardState, retrievability, schedule };
});
