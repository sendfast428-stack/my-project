/* 3D scenes for the Jamal Hossain v2 reel (Three.js, deterministic: setT(t) draws exactly time t).
   Election palette: green #0B5D3B / #2E8B57, red #D7263D, gold #F5C542, cream #F5F9F2.
   Each scene renders into its own transparent canvas: <canvas data-fx="three" data-k="road" data-t0=".." data-t1="..">. */
(function () {
  const T3 = window.THREE;
  const G1 = 0x0B5D3B, G2 = 0x2E8B57, RD = 0xD7263D, GD = 0xF5C542, CR = 0xF5F9F2, WD = 0x8A6A50;
  const c01 = x => Math.min(1, Math.max(0, x)), eo = x => 1 - Math.pow(1 - c01(x), 3), io = x => { x = c01(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
  const back = x => { x = c01(x); const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
  const M = (c, o = {}) => new T3.MeshStandardMaterial(Object.assign({ color: c, roughness: .7, metalness: 0 }, o));
  function mesh(g, m, x = 0, y = 0, z = 0) { const o = new T3.Mesh(g, m); o.position.set(x, y, z); o.castShadow = true; o.receiveShadow = true; return o; }
  function base(canvas, fov = 30) {
    const R = new T3.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
    R.setPixelRatio(1); R.setSize(canvas.width, canvas.height, false); R.shadowMap.enabled = true; R.shadowMap.type = T3.PCFShadowMap;
    R.outputColorSpace = T3.SRGBColorSpace; R.toneMapping = T3.ACESFilmicToneMapping; R.toneMappingExposure = 1.08; R.setClearColor(0x000000, 0);
    const S = new T3.Scene(); const cam = new T3.PerspectiveCamera(fov, canvas.width / canvas.height, .1, 400);
    S.add(new T3.HemisphereLight(0xFFFBF0, 0x40604A, 1.35));
    const sun = new T3.DirectionalLight(0xFFF1DC, 2.3); sun.position.set(-12, 24, 14); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
    Object.assign(sun.shadow.camera, { left: -26, right: 26, top: 26, bottom: -26, near: 1, far: 90 }); sun.shadow.bias = -0.0005; S.add(sun);
    const rim = new T3.DirectionalLight(0xF5C542, .8); rim.position.set(14, 8, -16); S.add(rim);
    return { R, S, cam, sun };
  }
  function tex(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T3.CanvasTexture(c); t.colorSpace = T3.SRGBColorSpace; t.anisotropy = 8; return t; }
  const FONT = '"Noto Sans Bengali","Montserrat",sans-serif';
  function pedestal(S, r = 6, y = 0) {
    const g = new T3.Group(); g.add(mesh(new T3.CylinderGeometry(r, r * 1.04, .9, 72), M(CR, { roughness: .5 }), 0, y - .45, 0));
    g.add(mesh(new T3.TorusGeometry(r * 1.02, .12, 12, 96).rotateX(Math.PI / 2), M(GD, { metalness: .6, roughness: .3 }), 0, y, 0));
    g.add(mesh(new T3.CylinderGeometry(r * 1.06, r * 1.1, .5, 72), M(G1, { roughness: .6 }), 0, y - 1.15, 0)); S.add(g); return g;
  }
  function pawn(col, cap = true) {
    const g = new T3.Group(); g.add(mesh(new T3.CapsuleGeometry(.42, 1.0, 6, 16), M(col, { roughness: .6 }), 0, .95, 0));
    g.add(mesh(new T3.SphereGeometry(.34, 24, 16), M(0xC68E62, { roughness: .6 }), 0, 2.05, 0));
    if (cap) g.add(mesh(new T3.CylinderGeometry(.3, .33, .16, 20), M(0xFFFFFF), 0, 2.32, 0)); return g;
  }
  function coin(r = .7) { const m = mesh(new T3.CylinderGeometry(r, r, .16, 40), [M(0xD9A520, { metalness: .8, roughness: .3 }), M(GD, { metalness: .7, roughness: .25 }), M(GD, { metalness: .7, roughness: .25 })]); return m; }
  const S3D = {};

  /* ---------- 1. map: Cumilla upazilas extruded, Chandina rises, pin drops ---------- */
  S3D.map = canvas => {
    const { R, S, cam } = base(canvas, 32); const D = window.MAPD; const lat0 = 23.45, lon0 = 91.05, k = 111 / 3.2, cl = Math.cos(lat0 * Math.PI / 180);
    const P = ([lon, lat]) => [(lon - lon0) * cl * k, (lat - lat0) * k]; const tiles = []; let ch = null, cc = [0, 0];
    D.forEach((u, i) => {
      const isC = u.name === 'Chandina'; const grp = new T3.Group();
      u.polys.forEach(poly => {
        const pts = poly.map(P); const sh = new T3.Shape(pts.map(([x, y]) => new T3.Vector2(x, y)));
        const g = new T3.ExtrudeGeometry(sh, { depth: 1, bevelEnabled: true, bevelSize: .05, bevelThickness: .05, bevelSegments: 2 }); g.rotateX(-Math.PI / 2);
        const m = mesh(g, M(isC ? G2 : 0xE9EFE6, { roughness: .55 })); grp.add(m);
        if (isC) { let sx = 0, sy = 0; pts.forEach(p => { sx += p[0]; sy += p[1]; }); cc = [sx / pts.length, -sy / pts.length]; }
        const eg = new T3.EdgesGeometry(g, 30); const l = new T3.LineSegments(eg, new T3.LineBasicMaterial({ color: isC ? GD : 0xB9CBB8 })); grp.add(l);
      });
      grp.userData = { i, isC }; S.add(grp); tiles.push(grp); if (isC) ch = grp;
    });
    const pin = new T3.Group(); pin.add(mesh(new T3.ConeGeometry(.55, 1.8, 32).rotateX(Math.PI), M(RD, { roughness: .35 }), 0, .9, 0));
    pin.add(mesh(new T3.SphereGeometry(.85, 32, 20), M(RD, { roughness: .35 }), 0, 2.2, 0)); pin.add(mesh(new T3.SphereGeometry(.36, 24, 16), M(0xFFFFFF), 0, 2.2, .6)); S.add(pin);
    const ripples = [0, 1].map(() => { const r = new T3.Mesh(new T3.RingGeometry(.9, 1.05, 64).rotateX(-Math.PI / 2), new T3.MeshBasicMaterial({ color: GD, transparent: true })); S.add(r); return r; });
    return t => {
      const a = -.55 + t * .05; const rad = 52 - 16 * eo(t / 3.2), h = 46 - 12 * eo(t / 3.2);
      cam.position.set(cc[0] + Math.sin(a) * rad * .55, h, cc[1] + Math.cos(a) * rad * .75); cam.lookAt(cc[0], 0, cc[1] - 2);
      tiles.forEach(g => { const p = back((t - g.userData.i * .04) / .6); g.scale.set(1, Math.max(.001, p * (g.userData.isC ? 1 + 2.2 * eo((t - 1.0) / .7) : 1)), 1); g.visible = p > .001; });
      const pd = eo((t - 1.7) / .45), bn = Math.sin(c01((t - 2.15) / .3) * Math.PI) * .6; pin.position.set(cc[0], 3.4 + (1 - pd) * 14 + bn, cc[1]); pin.visible = t > 1.7; pin.rotation.y = t * .8;
      ripples.forEach((r, i) => { const x = (t - 2.2 - i * .5) % 1.6 / 1.6; r.visible = t > 2.2 + i * .5; r.position.set(cc[0], 3.45, cc[1]); r.scale.setScalar(1 + x * 5); r.material.opacity = (1 - x) * .9; });
      R.render(S, cam);
    };
  };

  /* ---------- 2. fee: birth-registration certificate guarded, extra money bounces off, official fee stays ---------- */
  S3D.fee = canvas => {
    const { R, S, cam } = base(canvas, 30); pedestal(S, 6.2);
    const paper = tex(512, 700, (x, w, h) => {
      x.fillStyle = '#FFFFFF'; x.fillRect(0, 0, w, h); x.fillStyle = '#0B5D3B'; x.fillRect(0, 0, w, 120); x.fillStyle = '#F5C542'; x.fillRect(0, 120, w, 10);
      x.fillStyle = '#fff'; x.font = `700 50px ${FONT}`; x.textAlign = 'center'; x.fillText('জন্মনিবন্ধন সনদ', w / 2, 80);
      x.strokeStyle = '#D7263D'; x.lineWidth = 8; x.beginPath(); x.arc(w / 2, 230, 62, 0, 7); x.stroke(); x.fillStyle = '#D7263D'; x.font = `700 34px ${FONT}`; x.fillText('ইউপি', w / 2, 242);
      x.fillStyle = '#C9D6CC'; for (let i = 0; i < 8; i++) x.fillRect(60, 340 + i * 42, i % 3 === 2 ? 260 : 392, 16);
      x.fillStyle = '#0B5D3B'; x.fillRect(300, 630, 150, 6);
    });
    const doc = new T3.Group(); doc.add(mesh(new T3.BoxGeometry(5.2, 7.1, .14), [M(0xF3F3F3), M(0xF3F3F3), M(0xF3F3F3), M(0xF3F3F3), new T3.MeshStandardMaterial({ map: paper, roughness: .8 }), M(0xF3F3F3)]));
    doc.position.set(-.6, 4.2, 0); doc.rotation.set(-.12, .35, .04); S.add(doc);
    const fee = new T3.Group(); for (let i = 0; i < 3; i++) { const c = coin(.75); c.position.y = .1 + i * .18; fee.add(c); } fee.position.set(3.4, 0, 2.2); S.add(fee);
    const feeTag = new T3.Mesh(new T3.PlaneGeometry(2.6, .9), new T3.MeshBasicMaterial({ map: tex(260, 90, (x, w, h) => { x.fillStyle = '#0B5D3B'; x.beginPath(); x.roundRect(0, 0, w, h, 40); x.fill(); x.fillStyle = '#fff'; x.font = `700 44px ${FONT}`; x.textAlign = 'center'; x.fillText('সরকারি ফি', w / 2, 60); }), transparent: true })); S.add(feeTag);
    const extra = []; for (let i = 0; i < 9; i++) { const c = coin(.6); c.material = [M(0xB9B9B9, { metalness: .8, roughness: .3 }), M(0xD0D0D0, { metalness: .7 }), M(0xD0D0D0, { metalness: .7 })]; c.userData = { a: i * 0.7, d: .15 * i }; S.add(c); extra.push(c); }
    const dome = new T3.Mesh(new T3.SphereGeometry(5.6, 64, 32, 0, Math.PI * 2, 0, Math.PI / 2), new T3.MeshPhysicalMaterial({ color: 0x9FE0B8, transparent: true, opacity: .0, roughness: .1, metalness: 0, side: T3.DoubleSide, depthWrite: false })); S.add(dome);
    const check = new T3.Group(); check.add(mesh(new T3.CylinderGeometry(1.1, 1.1, .3, 48).rotateX(Math.PI / 2), M(G2, { roughness: .4 })));
    const ck = new T3.Shape(); ck.moveTo(-.55, 0); ck.lineTo(-.15, -.4); ck.lineTo(.6, .45); ck.lineTo(.42, .6); ck.lineTo(-.15, 0); ck.lineTo(-.4, .22); ck.closePath();
    check.add(mesh(new T3.ExtrudeGeometry(ck, { depth: .2, bevelEnabled: false }), M(0xFFFFFF), 0, 0, .15)); S.add(check);
    return t => {
      cam.position.set(9 * Math.sin(.35 + t * .04), 12, 28 - t * .3); cam.lookAt(0, 4.4, 0);
      const s = back(t / .6); doc.scale.setScalar(Math.max(.001, s)); doc.position.y = 4.2 + Math.sin(t * 1.3) * .12;
      fee.scale.setScalar(Math.max(.001, back((t - .5) / .5))); feeTag.position.set(3.4, 1.6 + Math.sin(t * 1.5) * .05, 2.6); feeTag.lookAt(cam.position); feeTag.scale.setScalar(Math.max(.001, back((t - .7) / .5)));
      const dp = eo((t - 2.2) / .6); dome.material.opacity = .22 * dp; dome.scale.setScalar(Math.max(.001, dp));
      extra.forEach((c, i) => { const u = t - 1.8 - c.userData.d; const ang = c.userData.a; if (u < 0) { c.visible = false; return; } c.visible = true;
        const fall = Math.min(u, .7) / .7; const r0 = 11; let x = Math.cos(ang) * r0 * (1 - .5 * fall), z = Math.sin(ang) * r0 * (1 - .5 * fall), y = 12 - 6 * fall;
        if (u > .7) { const b = u - .7; x = Math.cos(ang) * (5.5 + b * 9); z = Math.sin(ang) * (5.5 + b * 9); y = 6 + b * 3 - b * b * 6; }
        c.position.set(x, y, z); c.rotation.set(u * 6, u * 4, 0); c.visible = u < 2.2; });
      check.position.set(-.6, 8.9, .4); check.lookAt(cam.position); check.scale.setScalar(Math.max(.001, back((t - 3.2) / .5)));
      R.render(S, cam);
    };
  };

  /* ---------- 3. sacks: rice, lentils, wheat delivered to a family ---------- */
  S3D.sacks = canvas => {
    const { R, S, cam } = base(canvas, 30); pedestal(S, 7.4);
    const prof = []; for (let i = 0; i <= 20; i++) { const v = i / 20; prof.push(new T3.Vector2(1.15 + .25 * Math.sin(v * Math.PI) - (v > .85 ? (v - .85) * 5 : 0), v * 3.0)); }
    const sackG = new T3.LatheGeometry(prof, 48);
    const lab = (txt, col) => tex(256, 128, (x, w, h) => { x.fillStyle = col; x.beginPath(); x.roundRect(6, 6, w - 12, h - 12, 24); x.fill(); x.fillStyle = '#fff'; x.font = `800 70px ${FONT}`; x.textAlign = 'center'; x.fillText(txt, w / 2, 92); });
    const sacks = [['চাল', '#0B5D3B', 0xEFE6D2], ['ডাল', '#D7263D', 0xE8D9B8], ['গম', '#B8860B', 0xF0E3C0]].map(([t, c, col], i) => {
      const g = new T3.Group(); g.add(mesh(sackG, M(col, { roughness: .95 }))); g.add(mesh(new T3.TorusGeometry(.42, .1, 8, 24).rotateX(Math.PI / 2), M(0xB08850), 0, 2.85, 0));
      g.add(mesh(new T3.ConeGeometry(.45, .55, 12), M(col, { roughness: .95 }), 0, 3.2, 0));
      const l = new T3.Mesh(new T3.PlaneGeometry(2.1, 1.05), new T3.MeshStandardMaterial({ map: lab(t, c), transparent: true })); l.position.set(0, 1.45, 1.52); g.add(l); S.add(g); return g; });
    const house = new T3.Group(); house.add(mesh(new T3.BoxGeometry(3.2, 2.2, 2.6), M(0xF4EEE6), 0, 1.1, 0)); const rf = mesh(new T3.CylinderGeometry(0, 2.7, 1.5, 4), M(RD, { roughness: .5 }), 0, 2.95, 0); rf.rotation.y = Math.PI / 4; rf.scale.set(1.3, 1, 1.05); house.add(rf);
    house.add(mesh(new T3.BoxGeometry(.8, 1.3, .05), M(0x6B4A3A), 0, .65, 1.31)); house.position.set(3.6, 0, -2.2); house.rotation.y = -.4; S.add(house);
    const fam = [[0xFFFFFF, 1], [G2, 0], [0xE7A1B0, 0], [GD, 1]].map(([c, cap], i) => { const p = pawn(c, cap); p.scale.setScalar(i > 1 ? .72 : .95); p.position.set(2.0 + i * 1.05, 0, .9 + (i % 2) * .5); S.add(p); return p; });
    const hearts = []; for (let i = 0; i < 6; i++) { const h = new T3.Mesh(new T3.SphereGeometry(.22, 16, 12), new T3.MeshBasicMaterial({ color: RD, transparent: true })); S.add(h); hearts.push(h); }
    return t => {
      cam.position.set(-5 + t * .25, 12, 28 - t * .35); cam.lookAt(.6, 2.2, 0);
      sacks.forEach((g, i) => { const p = back((t - i * .3) / .55); g.scale.setScalar(Math.max(.001, p)); const mv = io((t - 2.4 - i * .25) / 1.3);
        g.position.set(-5.0 + i * 2.7 + mv * (2.2 - i * .5), 0, 2.4 - i * .3 - mv * 1.2); g.rotation.y = .12 + Math.sin(t * 1.2 + i) * .05; });
      house.scale.setScalar(Math.max(.001, back((t - 1.2) / .6))); fam.forEach((p, i) => p.scale.setScalar(Math.max(.001, back((t - 1.5 - i * .1) / .5)) * (i > 1 ? .72 : .95)));
      hearts.forEach((h, i) => { const u = (t - 3.9 - i * .18); h.visible = u > 0 && u < 1.6; h.position.set(2.6 + Math.sin(i * 2) * 1.4, 3 + u * 2.2, 1 + Math.cos(i) * .6); h.material.opacity = 1 - u / 1.6; });
      R.render(S, cam);
    };
  };

  /* ---------- 4. road: muddy village road -> puddles dry -> paved in 3 steps (also used as the closing "developed ward") ---------- */
  S3D.road = (canvas, opt = {}) => {
    const { R, S, cam } = base(canvas, canvas.height > 1300 ? 50 : 32);
    const ground = mesh(new T3.BoxGeometry(40, 1.2, 40), M(0x9CC48A), 0, -.6, 0); ground.castShadow = false; S.add(ground);
    S.add(mesh(new T3.BoxGeometry(40.2, 2.4, 40.2), M(0x8A6A55), 0, -2.3, 0));
    const curve = new T3.CatmullRomCurve3([[-22, 0, 14], [-10, 0, 8], [-2, 0, 2], [4, 0, -6], [12, 0, -10], [22, 0, -12]].map(p => new T3.Vector3(...p)));
    function ribbon(width, y, n = 240) { const pos = [], idx = [], Pp = curve.getSpacedPoints(n);
      for (let i = 0; i <= n; i++) { const p = Pp[i], tg = curve.getTangentAt(i / n), nx = -tg.z, nz = tg.x, l = Math.hypot(nx, nz);
        pos.push(p.x + nx / l * width / 2, y, p.z + nz / l * width / 2, p.x - nx / l * width / 2, y, p.z - nz / l * width / 2); if (i < n) { const a = i * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); } }
      const g = new T3.BufferGeometry(); g.setAttribute('position', new T3.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); return g; }
    const flat = (g, c, o = {}) => { const m = new T3.Mesh(g, M(c, Object.assign({ side: T3.DoubleSide }, o))); m.receiveShadow = true; S.add(m); return m; };
    flat(ribbon(4.2, .02), 0x9B7653, { roughness: 1 }); const asph = flat(ribbon(4.0, .09), 0x3A3F44, { roughness: .7 }); const edge = flat(ribbon(4.6, .06), 0xEDEDE6); const NI = 240 * 6;
    const dashes = []; for (let i = 0; i < 40; i++) { const u = (i + .5) / 40, p = curve.getPointAt(u), tg = curve.getTangentAt(u);
      const d = new T3.Mesh(new T3.BoxGeometry(.9, .03, .16), M(0xFFFFFF, { emissive: 0xffffff, emissiveIntensity: .25 })); d.position.set(p.x, .12, p.z); d.rotation.y = -Math.atan2(tg.z, tg.x); d.userData.u = u; S.add(d); dashes.push(d); }
    const puddles = []; [[.12, .6], [.22, -.8], [.33, .3], [.45, -.5], [.58, .7], [.7, -.2], [.84, .5]].forEach(([u, o], i) => { const p = curve.getPointAt(u), tg = curve.getTangentAt(u);
      const m = new T3.Mesh(new T3.CircleGeometry(1, 28).rotateX(-Math.PI / 2), M(0x8FB3D9, { roughness: .1, metalness: .2, transparent: true, opacity: .85 })); m.position.set(p.x - tg.z * o, .05, p.z + tg.x * o); m.userData.k = 1.3 + (i % 3) * .3; S.add(m); puddles.push(m); });
    const pond = new T3.Group(); pond.position.set(-9, 0, -7); S.add(pond);
    pond.add(flat(new T3.CircleGeometry(5, 48).rotateX(-Math.PI / 2), 0x7FA9D6, { roughness: .15, metalness: .15 })); pond.children[0].position.y = .03;
    const rim = flat(new T3.RingGeometry(5, 5.6, 48).rotateX(-Math.PI / 2), 0x7E9A62); pond.add(rim); rim.position.y = .04;
    const ghat = new T3.Group(); ghat.position.set(3.6, 0, 3.6); ghat.rotation.y = -Math.PI / 4; pond.add(ghat);
    for (let i = 0; i < 5; i++) ghat.add(mesh(new T3.BoxGeometry(3.2, .22, .6), M(0xC0705A), 0, .55 - i * .11, -i * .55));
    [-1.8, 1.8].forEach(x => ghat.add(mesh(new T3.BoxGeometry(.4, .9, 3), M(0xB0624E), x, .35, -1.1)));
    const ROOF = [RD, G1, GD, 0xC0705A, G2]; const houses = [];
    [[-14, 4, .3], [-6, 11, -.4], [-3, -2.5, .6], [5, 3, .2], [9, -2, -.5], [15, -5, .4], [8, -15, .1], [16, -17, -.3], [-16, 16, .5], [0, 12, -.2], [-18, -2, .2], [18, 6, -.6]].forEach(([x, z, r], k) => {
      const g = new T3.Group(); g.position.set(x, 0, z); g.rotation.y = r; g.add(mesh(new T3.BoxGeometry(3.2, 1.9, 2.4), M(0xF4EEE8), 0, .95, 0));
      const rf = mesh(new T3.CylinderGeometry(0, 2.6, 1.4, 4), M(ROOF[k % 5], { roughness: .55 }), 0, 2.6, 0); rf.rotation.y = Math.PI / 4; rf.scale.set(1.35, 1, 1); g.add(rf);
      g.add(mesh(new T3.BoxGeometry(.7, 1.1, .05), M(0x6B4A3A), 0, .55, 1.22)); [-1, 1].forEach(s => g.add(mesh(new T3.BoxGeometry(.55, .5, .05), M(0x9FC6E8, { emissive: 0x334455, emissiveIntensity: .2 }), s, 1.15, 1.22)));
      S.add(g); houses.push(g); });
    const trees = []; let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647; const CP = curve.getSpacedPoints(60);
    for (let i = 0; i < 50; i++) { const x = rnd() * 38 - 19, z = rnd() * 38 - 19; let ok = true; for (const p of CP) if (Math.hypot(p.x - x, p.z - z) < 3.6) ok = false;
      for (const h of houses) if (Math.hypot(h.position.x - x, h.position.z - z) < 3.2) ok = false; if (Math.hypot(x + 9, z + 7) < 6.4) ok = false; if (!ok) continue;
      const g = new T3.Group(); g.position.set(x, 0, z); const s = .8 + rnd() * .6; g.userData.s = s; g.add(mesh(new T3.CylinderGeometry(.18, .26, 1.6, 6), M(0x7A5A44), 0, .8, 0));
      g.add(mesh(new T3.IcosahedronGeometry(1.15, 1), M([0x4F8E55, 0x6FAA62, 0x3F7F4A][i % 3], { flatShading: true }), 0, 2.2, 0)); S.add(g); trees.push(g); }
    // street lights appear with the finished road (the "developed ward")
    const lamps = []; for (let i = 0; i < 6; i++) { const u = .1 + i * .16, p = curve.getPointAt(u), tg = curve.getTangentAt(u); const g = new T3.Group(); g.position.set(p.x - tg.z * 3, 0, p.z + tg.x * 3);
      g.add(mesh(new T3.CylinderGeometry(.08, .1, 3.2, 8), M(0x555B60, { metalness: .6 }), 0, 1.6, 0)); g.add(mesh(new T3.SphereGeometry(.28, 16, 12), new T3.MeshStandardMaterial({ color: GD, emissive: GD, emissiveIntensity: 1.2 }), 0, 3.3, 0)); S.add(g); lamps.push(g); }
    const T = opt.final ? { dry: -9, pave: [-9, -9, -9], line: -9 } : { dry: 1.4, pave: [2.7, 3.9, 5.1], line: 6.2 };
    return t => {
      if (opt.final) { const a = .6 + t * .05; cam.position.set(Math.cos(a) * (40 - t * .8), 34 + t * .9, Math.sin(a) * (40 - t * .8)); }
      else { const a = 1.0 + t * .035; cam.position.set(Math.cos(a) * (44 - t * 1.5), 46 - t * 1.2, Math.sin(a) * (44 - t * 1.5)); }
      cam.lookAt(0, -1, 0);
      houses.forEach((h, i) => h.scale.setScalar(Math.max(.0001, back((t - i * .06) / .5))));
      trees.forEach((g, i) => g.scale.setScalar(Math.max(.0001, back((t - .2 - (i % 20) * .03) / .5) * g.userData.s)));
      puddles.forEach((p, i) => { const s = 1 - eo((t - T.dry - i * .1) / .6); p.visible = s > .01; p.scale.set(p.userData.k * Math.max(.01, s), 1, .8 * Math.max(.01, s)); });
      const f = T.pave.reduce((a, t0) => a + eo((t - t0) / .9) / 3, 0); const cnt = Math.floor(f * NI / 6) * 6; asph.geometry.setDrawRange(0, cnt); edge.geometry.setDrawRange(0, cnt);
      dashes.forEach(d => d.visible = t > T.line + d.userData.u * .7);
      lamps.forEach((l, i) => { const s = opt.final ? back((t - .6 - i * .12) / .5) : 0; l.visible = s > .001; l.scale.setScalar(Math.max(.001, s)); });
      R.render(S, cam);
    };
  };

  /* ---------- 5. fund: help-fund box, coins and notes drop in, hearts rise ---------- */
  S3D.fund = canvas => {
    const { R, S, cam } = base(canvas, 30); pedestal(S, 6.2);
    const front = tex(512, 420, (x, w, h) => { x.fillStyle = '#0B5D3B'; x.fillRect(0, 0, w, h); x.strokeStyle = '#F5C542'; x.lineWidth = 12; x.strokeRect(18, 18, w - 36, h - 36);
      x.fillStyle = '#D7263D'; x.beginPath(); const cx = w / 2, cy = 150; x.moveTo(cx, cy + 70); x.bezierCurveTo(cx - 120, cy - 10, cx - 60, cy - 100, cx, cy - 40); x.bezierCurveTo(cx + 60, cy - 100, cx + 120, cy - 10, cx, cy + 70); x.fill();
      x.fillStyle = '#fff'; x.font = `800 64px ${FONT}`; x.textAlign = 'center'; x.fillText('সহায়তা তহবিল', w / 2, 330); });
    const side = M(0x0E6A44, { roughness: .45 }); const box = new T3.Group();
    box.add(mesh(new T3.BoxGeometry(5.2, 4.2, 3.6), [side, side, side, side, new T3.MeshStandardMaterial({ map: front, roughness: .45 }), side], 0, 2.1, 0));
    box.add(mesh(new T3.BoxGeometry(5.4, .3, 3.8), M(GD, { metalness: .6, roughness: .3 }), 0, 4.35, 0)); box.add(mesh(new T3.BoxGeometry(2.4, .32, .35), M(0x123B2A), 0, 4.38, 0)); S.add(box);
    const drops = []; for (let i = 0; i < 10; i++) { const isNote = i % 3 === 1; const o = isNote ? mesh(new T3.BoxGeometry(1.6, .04, .8), M(0x9CCB8A, { roughness: .8 })) : coin(.45); o.userData = { d: i * .32, x: (i % 2 ? .4 : -.4) }; S.add(o); drops.push(o); }
    const hearts = []; for (let i = 0; i < 7; i++) { const h = new T3.Mesh(new T3.SphereGeometry(.24, 16, 12), new T3.MeshBasicMaterial({ color: i % 2 ? RD : GD, transparent: true })); S.add(h); hearts.push(h); }
    const ppl = [[0xFFFFFF, 1], [0xE7A1B0, 0], [G2, 1]].map(([c, cap], i) => { const p = pawn(c, cap); p.position.set(-4.2 + i * .1, 0, 1.5 + i * 1.1); p.rotation.y = .9; S.add(p); return p; });
    return t => {
      cam.position.set(7 * Math.sin(.5 + t * .04), 12, 26 - t * .25); cam.lookAt(0, 3.6, 0);
      box.scale.setScalar(Math.max(.001, back(t / .6))); ppl.forEach((p, i) => p.scale.setScalar(Math.max(.001, back((t - .6 - i * .15) / .5)) * (i === 1 ? .75 : .95)));
      drops.forEach(o => { const u = t - 1.2 - o.userData.d; o.visible = u > 0 && u < .75; const p = c01(u / .7); o.position.set(o.userData.x, 11 - 6.6 * p * p, 0); o.rotation.set(u * 5, u * 3, u * 2); });
      hearts.forEach((h, i) => { const u = (t - 2.2 - i * .35) % 2.4; h.visible = t > 2.2 + i * .35; h.position.set(Math.sin(i * 1.7) * 1.8, 4.8 + u * 2.4, Math.cos(i) * .8); h.material.opacity = c01(1 - u / 2.4); h.scale.setScalar(.8 + u * .3); });
      R.render(S, cam);
    };
  };

  /* ---------- 6. umbrella: everyone under one umbrella, day turns to night ---------- */
  S3D.umbrella = canvas => {
    const { R, S, cam, sun } = base(canvas, 30); pedestal(S, 7.2);
    const ub = new T3.Group(); const segs = 10;
    for (let i = 0; i < segs; i++) { const g = new T3.SphereGeometry(5.2, 6, 10, i * Math.PI * 2 / segs, Math.PI * 2 / segs, 0, Math.PI / 2.6); const m = mesh(g, M(i % 2 ? CR : G2, { roughness: .55, side: T3.DoubleSide })); m.scale.y = .55; ub.add(m); }
    ub.add(mesh(new T3.CylinderGeometry(.09, .09, 7.2, 12), M(0x6B6B6B, { metalness: .7 }), 0, -1.8, 0)); ub.add(mesh(new T3.SphereGeometry(.22, 16, 12), M(GD, { metalness: .6 }), 0, 2.95, 0));
    ub.position.y = 7.2; ub.scale.y = 1; S.add(ub);
    const cols = [[0xFFFFFF, 1], [G2, 1], [0xE7A1B0, 0], [GD, 0], [RD, 1], [0x9FC6E8, 0], [0xFFFFFF, 1]];
    const ppl = cols.map(([c, cap], i) => { const p = pawn(c, cap); const a = -1.1 + i * .37, r = i % 2 ? 2.4 : 3.6; p.position.set(Math.sin(a) * r, 0, Math.cos(a) * r * .8); p.userData.s = i % 3 === 2 ? 1.0 : 1.3; S.add(p); return p; });
    const sunB = new T3.Mesh(new T3.SphereGeometry(1.2, 32, 20), new T3.MeshBasicMaterial({ color: GD })); S.add(sunB);
    const moon = new T3.Mesh(new T3.SphereGeometry(1.0, 32, 20), new T3.MeshBasicMaterial({ color: 0xF5F9F2 })); S.add(moon);
    const hemi = S.children.find(o => o.isHemisphereLight);
    return t => {
      cam.position.set(6 * Math.sin(-.3 + t * .05), 11, 31 - t * .3); cam.lookAt(0, 4.6, 0);
      ub.scale.setScalar(Math.max(.001, back((t - .3) / .7))); ub.rotation.y = t * .25;
      ppl.forEach((p, i) => p.scale.setScalar(Math.max(.001, back((t - .9 - i * .12) / .45)) * p.userData.s));
      const n = io((t - 2.6) / 1.2); const arc = a => [Math.cos(a) * 11, 6 + Math.sin(a) * 6, -8];
      const sp = arc(Math.PI * (.25 + .6 * n)); sunB.position.set(...sp); sunB.visible = n < .95;
      const mp = arc(Math.PI * (-.35 + .6 * n)); moon.position.set(...mp); moon.visible = n > .05;
      sun.intensity = 2.3 - 1.4 * n; sun.color.setRGB(1, .95 - .15 * n, .86 + .1 * n); hemi.intensity = 1.35 - .5 * n;
      R.render(S, cam);
    };
  };

  const made = {};
  window.FX.three = (el, t) => {
    const t0 = +el.dataset.t0, t1 = +el.dataset.t1; if (t < t0 - .05 || t > t1 + 1.0) return;
    if (!made[el.id]) { el.width = +el.getAttribute('width'); el.height = +el.getAttribute('height'); made[el.id] = S3D[el.dataset.k](el, { final: el.dataset.final === '1' }); }
    made[el.id](Math.max(0, t - t0));
  };
})();
