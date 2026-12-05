/* „Urechi” pentru lumini: din sunet scoate volumul în timp, momentele în care muzica urcă, cade sau se oprește
   și o propunere de cue-uri. Totul local, fără servicii externe. Aude energia, nu versurile.
   Folosit de urechi/index.html; merge și în Node (module.exports). */
(function (root) {
  'use strict';
  const HOP = 0.25;                                    // secunde pe cadru

  /* eșantioane mono -> două curbe în dB: tot spectrul și doar joasele (bas, tobă mare) */
  function frames(x, rate) {
    const n = Math.round(rate * HOP), count = Math.floor(x.length / n);
    const full = new Float64Array(count), low = new Float64Array(count);
    const a = 1 - Math.exp(-2 * Math.PI * 150 / rate);
    let l1 = 0, l2 = 0;
    for (let k = 0; k < count; k++) {
      let s = 0, sl = 0;
      for (let i = k * n; i < (k + 1) * n; i++) {
        const v = x[i]; l1 += a * (v - l1); l2 += a * (l1 - l2);
        s += v * v; sl += l2 * l2;
      }
      full[k] = s / n; low[k] = sl / n;                // energii liniare
    }
    return { full, low };
  }
  const db = e => 10 * Math.log10(e + 1e-12);
  const mean = (a, i, j) => { i = Math.max(0, i); j = Math.min(a.length, j); let s = 0; for (let k = i; k < j; k++) s += a[k]; return j > i ? s / (j - i) : 0; };
  const pct = (a, p) => { const s = Array.from(a).sort((u, v) => u - v); return s.length ? s[Math.min(s.length - 1, Math.floor(p * s.length))] : 0; };

  function lookFor(rel) {                              // rel = dB față de părțile tari ale piesei
    return rel >= -1.5 ? 'E' : rel >= -3.5 ? 'D' : rel >= -6.5 ? 'C' : rel >= -12 ? 'B' : 'A';
  }

  /* cât durează trecerea: bruscă (snap) sau în rampă */
  function transition(level, k) {
    const from = db(mean(level.e, k - 14, k - 6)), to = db(mean(level.e, k + 6, k + 14));
    const span = to - from; if (!span) return { k, fade: 0 };
    const part = i => (db(mean(level.e, i - 1, i + 2)) - from) / span;
    let a = k, b = k;
    while (a > k - 14 && part(a) > 0.2) a--;
    while (b < k + 14 && part(b) < 0.8) b++;
    const sec = (b - a) * HOP;
    return { k: a + 1, fade: sec <= 1 ? 0 : Math.min(6, Math.round(sec * 2) / 2) };
  }

  function analyze(samples, rate, opt) {
    const o = Object.assign({ step: 3, minGap: 6 }, opt);   // step: salt minim în dB; minGap: secunde între cue-uri
    const { full, low } = frames(samples, rate), N = full.length;
    const L = Array.from(full, db), Lo = Array.from(low, db);
    if (!N) return { hop: HOP, loud: L, low: Lo, cues: [], duration: 0 };
    const loudRef = pct(L, 0.95);
    let first = L.findIndex(v => v > loudRef - 30), last = N - 1;
    if (first < 0) first = 0;
    while (last > first && L[last] <= loudRef - 30) last--;

    const W = 14;                                      // 3,5 s înainte și după
    const diff = new Float64Array(N), dlow = new Float64Array(N);
    for (let k = first + 4; k < last - 4; k++) {
      diff[k] = db(mean(full, k, k + W)) - db(mean(full, Math.max(first, k - W), k));
      dlow[k] = db(mean(low, k, k + W)) - db(mean(low, Math.max(first, k - W), k));
    }
    const score = k => Math.max(Math.abs(diff[k]) / o.step, Math.abs(dlow[k]) / (o.step * 2.5));

    const gap = Math.round(o.minGap / HOP), cand = [];
    for (let k = first + 4; k < last - 4; k++) if (score(k) >= 1) cand.push(k);
    cand.sort((a, b) => score(b) - score(a));
    const picked = [];
    for (const k of cand) if (k - first >= gap / 2 && last - k >= gap / 2 && picked.every(p => Math.abs(p - k) >= gap)) picked.push(k);

    /* opriri scurte: aproape liniște în mijlocul muzicii */
    const stops = [];
    for (let k = first + 8; k < last - 12; k++) {
      const around = Math.min(db(mean(full, k - 12, k - 2)), db(mean(full, k + 6, k + 16)));   // tare și înainte, și după
      if (L[k] < around - 12 && L[k + 1] < around - 10) { stops.push(k); k += gap; }
    }
    const marks = picked.filter(p => stops.every(s => Math.abs(s - p) >= gap / 2)).map(k => ({ k, stop: false }))
      .concat(stops.map(k => ({ k, stop: true }))).sort((a, b) => a.k - b.k);

    const level = { e: full };
    for (const m of marks) if (!m.stop) Object.assign(m, transition(level, m.k)); else m.fade = 0;
    marks.sort((a, b) => a.k - b.k);

    const cues = [], edges = [first].concat(marks.map(m => m.k), [last + 1]);
    for (let i = 0; i < edges.length - 1; i++) {
      const a = edges[i], b = edges[i + 1];
      const rel = db(mean(full, a + 2, Math.max(a + 3, b - 2))) - loudRef;
      const lowRel = db(mean(low, a, b)) - pct(Lo, 0.9);
      const prev = cues[cues.length - 1], m = i ? marks[i - 1] : null;
      let look = lookFor(rel), what;
      if (!m) what = 'început';
      else if (m.stop) { what = 'oprire scurtă'; look = 'A'; }
      else if (rel - prev.rel >= 1.5) what = lowRel - prev.lowRel >= 6 ? 'urcă, intră joasele (bas/tobă)' : 'urcă';
      else if (rel - prev.rel <= -1.5) what = prev.lowRel - lowRel >= 6 ? 'cade, ies joasele (bas/tobă)' : 'cade';
      else what = lowRel - prev.lowRel >= 6 ? 'intră joasele (bas/tobă)' : prev.lowRel - lowRel >= 6 ? 'ies joasele (bas/tobă)' : 'schimbare mică';
      const t = a * HOP, fade = m ? m.fade : 3;
      cues.push({ t, what, look, fade, rel, lowRel, strength: m && !m.stop ? score(Math.min(N - 1, Math.max(0, a))) : 1 });
    }
    cues.push({ t: (last + 1) * HOP, what: 'se termină sunetul', look: 'A', fade: 4, rel: -99, lowRel: -99, strength: 1 });
    return { hop: HOP, loud: L, low: Lo, loudRef, cues, duration: N * HOP };
  }

  const clock = t => { const s = Math.max(0, Math.round(t)), h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = String(s % 60).padStart(2, '0'); return h ? `${h}:${String(m).padStart(2, '0')}:${x}` : `${m}:${x}`; };
  const csv = cues => ['nr;timp;ce se aude;look propus;trecere'].concat(cues.map((c, i) => [i + 1, clock(c.t), c.what, c.look, c.fade ? `fade ${String(c.fade).replace('.', ',')}s` : 'snap'].join(';'))).join('\n');

  const api = { analyze, clock, csv, HOP };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.Urechi = api;
})(this);
