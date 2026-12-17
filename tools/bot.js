// self-driving measurement: window.__bot(level, diff, opts) drives one level and reports each stretch
window.__bot = (level, diff, opts = {}) => {
  const g = __g, K = g.K, wrap = a => Math.atan2(Math.sin(a), Math.cos(a));
  g.setDiff(diff); g.SAVE.level = level; g.SAVE.car = opts.car || 'sedan'; g.SAVE.ups = {};
  g.startLevel(); g.goIntro();
  const G = g.G, legs = G.legs.slice(), dist = G.dist.slice(), out = [], dt = 1 / 30;
  let t = 0, legT = 0, idx = 0, path = [], rT = 0, sx = g.player.x, sz = g.player.z, sT = 0, rev = 0, rs = 1, near = false, bal = 0, minBal = 1e9, hits = 0, boosts = 0, maxHeat = 0, dmg = 0, drv = 0, revs = 0, lx = g.player.x, lz = g.player.z, fx = lx, fz = lz;
  const clean = !opts.real;
  G.time = clean ? 9999 : G.time;
  bal = legs[0]; const fin = () => idx > g.crew.length;
  while (t < 600 && G.mode === 'play') {
    const p = g.player, c = g.crew[G.crewIdx], tg = c ? c : g.finish;
    if ((rT -= dt) <= 0) { rT = .5; path = g.route(p.x, p.z, tg.x, tg.z).path.slice() }
    const dT = Math.hypot(tg.x - p.x, tg.z - p.z);
    let ax = tg.x, az = tg.z; if (dT <= 26 && dT > 7) { const nr = g.nearestRoad(tg.x, tg.z); if (nr) { const q = g.pointAt(nr.e, nr.s); if (Math.hypot(q[0] - p.x, q[1] - p.z) > 7 && !near) { ax = q[0]; az = q[1] } else near = true } }
    if (dT > 26 && path.length) {
      while (path.length > 1 && Math.hypot(g.NODES[path[0]].x - p.x, g.NODES[path[0]].z - p.z) < 13) path.shift();
      const n = g.NODES[path[0]];
      if (path.length > 1 || Math.hypot(n.x - p.x, n.z - p.z) > 13) { ax = n.x; az = n.z }
    }
    const diffA = wrap(Math.atan2(ax - p.x, az - p.z) - p.h), dA = Math.hypot(ax - p.x, az - p.z);
    let vt = Math.min(opts.vmax || 30, 9 + dA * .45); if (Math.abs(diffA) > .5) vt = 7; if (Math.abs(diffA) > 1.4) vt = 4;
    K.a = diffA > .04; K.d = diffA < -.04; K.w = p.vf < vt; K.s = p.vf > vt + 3; K[' '] = false;
    if (rev > 0) { rev -= dt; K.w = false; K.s = true; K.a = rs > 0; K.d = rs < 0 }
    else { sT += dt; if (sT > 1.5) { if (Math.hypot(p.x - sx, p.z - sz) < 3) { rev = 1.1; revs++; rs = diffA > 0 ? -1 : 1 } sT = 0; sx = p.x; sz = p.z } }
    if (clean) { G.heat = 0; G.health = 100; G.time = 9999 }
    const h0 = G.health;
    g.update(dt); t += dt; legT += dt; bal -= dt; drv += Math.hypot(g.player.x - lx, g.player.z - lz); lx = g.player.x; lz = g.player.z;
    if (G.health < h0) dmg += h0 - G.health;
    maxHeat = Math.max(maxHeat, G.heat);
    if (G.crewIdx > idx || G.mode !== 'play') {
      if (G.crewIdx > idx || G.mode === 'over') { minBal = Math.min(minBal, bal); if (legs[idx + 1]) bal += legs[idx + 1]; out.push({ m: Math.round(dist[idx]), given: +legs[idx].toFixed(1), used: +legT.toFixed(1), v: +(dist[idx] / legT).toFixed(1), drv: Math.round(drv), revs, from: [Math.round(fx), Math.round(fz)], to: [Math.round(tg.x), Math.round(tg.z)] }); drv = 0; revs = 0; fx = g.player.x; fz = g.player.z }
      near = false; idx = G.crewIdx + (G.mode !== 'play' ? 1 : 0); legT = 0;
    }
  }
  K.w = K.a = K.d = K.s = false;
  const res = document.getElementById('ovT').textContent;
  return { level, diff, result: G.mode === 'over' ? res : 'unfinished', total: +t.toFixed(1), minBal: +minBal.toFixed(1), timeLeft: +G.time.toFixed(1), maxHeat: +maxHeat.toFixed(1), dmg: Math.round(dmg), boostsUsed: g.boosts.filter(b => b.st !== 'wait').length + '/' + g.boosts.length, legs: out };
};
