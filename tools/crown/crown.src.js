/* Couronne 3D en or et cristaux — page d'accueil.
 * Source : tools/crown/crown.src.js  →  assets/js/crown.js
 * Rebuild : cd tools/crown && npm i && npm run build
 */
import {
  WebGLRenderer, Scene, PerspectiveCamera, Group, Mesh, BufferGeometry, Float32BufferAttribute,
  MeshPhysicalMaterial, LatheGeometry, SphereGeometry, TorusGeometry, TubeGeometry, CatmullRomCurve3,
  Vector2, Vector3, DoubleSide, PMREMGenerator, ACESFilmicToneMapping, SRGBColorSpace, DirectionalLight,
  PointLight, Sprite, SpriteMaterial, CanvasTexture, AdditiveBlending, BoxGeometry, Points, PointsMaterial,
  CylinderGeometry, Color
} from 'three';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';

const host = document.querySelector('[data-crown]');
if (host) {
  try { init(host); } catch (e) { /* le SVG de secours reste affiché */ }
}

function init(host) {
  const probe = document.createElement('canvas');
  if (!(probe.getContext('webgl2') || probe.getContext('webgl'))) return;

  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const renderer = new WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.toneMapping = ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.15;
  renderer.outputColorSpace = SRGBColorSpace;
  renderer.domElement.setAttribute('aria-hidden', 'true');
  host.appendChild(renderer.domElement);

  const scene = new Scene();
  const pmrem = new PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.03).texture;

  const camera = new PerspectiveCamera(28, 1, 0.1, 50);
  camera.position.set(0, 1.55, 6.2);
  camera.lookAt(0, 0.62, 0);

  const key = new DirectionalLight(0xfff0d8, 2.4); key.position.set(3, 5, 4); scene.add(key);
  const rim = new DirectionalLight(0x6f8cff, 1.6); rim.position.set(-4, 2, -3); scene.add(rim);
  const spark = new PointLight(0xffffff, 18, 10); spark.position.set(1.5, 2.2, 3); scene.add(spark);

  /* ---------- Matériaux ---------- */
  const gold = new MeshPhysicalMaterial({ color: 0xe0aa4e, metalness: 1, roughness: 0.13, clearcoat: 0.5, clearcoatRoughness: 0.1, envMapIntensity: 1.35, side: DoubleSide });
  const goldDark = new MeshPhysicalMaterial({ color: 0xa8752f, metalness: 1, roughness: 0.32, envMapIntensity: 0.9, side: DoubleSide });
  const diamond = new MeshPhysicalMaterial({ color: 0xdfe9ff, metalness: 0.85, roughness: 0, iridescence: 1, iridescenceIOR: 2.2, iridescenceThicknessRange: [200, 900], clearcoat: 1, envMapIntensity: 2.6, flatShading: true });
  const sapphire = new MeshPhysicalMaterial({ color: 0x0f34d8, metalness: 0.55, roughness: 0.02, iridescence: 0.6, iridescenceIOR: 1.7, clearcoat: 1, envMapIntensity: 2.2, flatShading: true });
  const ruby = new MeshPhysicalMaterial({ color: 0xd0103a, metalness: 0.55, roughness: 0.02, iridescence: 0.5, clearcoat: 1, envMapIntensity: 2.2, flatShading: true });
  const velvet = new MeshPhysicalMaterial({ color: 0x0a1a66, roughness: 1, metalness: 0, sheen: 0.8, sheenRoughness: 0.5, sheenColor: new Color(0x2f4fd8), envMapIntensity: 0.35 });

  const crown = new Group();
  scene.add(crown);

  /* ---------- Paroi à 8 pointes ---------- */
  const N = 8, SEG = 480, ROWS = 28, H0 = 0.5, HS = 0.78;
  const topY = (t) => H0 + HS * Math.pow((1 + Math.cos(N * t)) / 2, 3.2);
  const rad = (y) => 1 + 0.13 * y;
  function wall(scale) {
    const pos = [], uv = [], idx = [];
    for (let i = 0; i <= SEG; i++) {
      const t = (i / SEG) * Math.PI * 2, ty = topY(t);
      for (let j = 0; j <= ROWS; j++) {
        const y = (j / ROWS) * ty, r = rad(y) * scale;
        pos.push(Math.sin(t) * r, y, Math.cos(t) * r);
        uv.push(i / SEG, j / ROWS);
      }
    }
    for (let i = 0; i < SEG; i++) for (let j = 0; j < ROWS; j++) {
      const a = i * (ROWS + 1) + j, b = a + ROWS + 1;
      idx.push(a, b, a + 1, b, b + 1, a + 1);
    }
    const g = new BufferGeometry();
    g.setAttribute('position', new Float32BufferAttribute(pos, 3));
    g.setAttribute('uv', new Float32BufferAttribute(uv, 2));
    g.setIndex(idx); g.computeVertexNormals();
    return g;
  }
  crown.add(new Mesh(wall(1), gold));
  crown.add(new Mesh(wall(0.955), goldDark));

  // Liseré arrondi qui épouse le haut des pointes
  const edge = [];
  for (let i = 0; i < SEG; i += 2) {
    const t = (i / SEG) * Math.PI * 2, y = topY(t), r = rad(y) * 0.978;
    edge.push(new Vector3(Math.sin(t) * r, y, Math.cos(t) * r));
  }
  crown.add(new Mesh(new TubeGeometry(new CatmullRomCurve3(edge, true), 600, 0.032, 10, true), gold));

  // Anneaux de la base et du bandeau
  [[0, 0.07], [0.42, 0.045]].forEach(([y, tube]) => {
    const ring = new Mesh(new TorusGeometry(rad(y) * 0.985, tube, 18, 160), gold);
    ring.rotation.x = Math.PI / 2; ring.position.y = y; crown.add(ring);
  });
  // Perles le long du bandeau
  const pearlG = new SphereGeometry(0.03, 14, 10);
  for (let i = 0; i < 64; i++) {
    const t = (i / 64) * Math.PI * 2, r = rad(0.42) * 1.035;
    const p = new Mesh(pearlG, gold); p.position.set(Math.sin(t) * r, 0.42, Math.cos(t) * r); crown.add(p);
  }

  /* ---------- Pierres taillées ---------- */
  function brilliant(size) {
    const pts = [new Vector2(0, -0.62), new Vector2(0.5, -0.08), new Vector2(1, 0), new Vector2(0.92, 0.12), new Vector2(0.58, 0.26), new Vector2(0, 0.26)];
    const g = new LatheGeometry(pts, 12);
    g.rotateX(Math.PI / 2); // la table regarde +Z
    g.scale(size, size, size);
    return g;
  }
  const gemSpots = [];
  const outward = (mesh, t, r, y) => {
    mesh.position.set(Math.sin(t) * r, y, Math.cos(t) * r);
    mesh.lookAt(Math.sin(t) * r * 3, y, Math.cos(t) * r * 3);
  };
  const bigG = brilliant(0.13), smallG = brilliant(0.075), tipG = brilliant(0.085);
  const bezel = new TorusGeometry(0.135, 0.022, 10, 36);
  for (let i = 0; i < N; i++) {
    const t = (i / N) * Math.PI * 2, tm = t + Math.PI / N;
    // Gros saphirs sous chaque pointe + serti or
    const y = 0.21, r = rad(y) * 1.03;
    const s = new Mesh(bigG, i % 2 ? ruby : sapphire); outward(s, t, r, y); crown.add(s);
    const b = new Mesh(bezel, gold); outward(b, t, r - 0.01, y); crown.add(b);
    gemSpots.push({ t, r: r + 0.08, y, big: true });
    // Diamants entre les pointes
    const d = new Mesh(smallG, diamond); outward(d, tm, rad(0.22) * 1.02, 0.22); crown.add(d);
    gemSpots.push({ t: tm, r: rad(0.22) * 1.08, y: 0.22 });
    // Cristal au sommet de chaque pointe
    const ty = topY(t) + 0.06, tr = rad(ty) * 0.98;
    const c = new Mesh(tipG, diamond); c.position.set(Math.sin(t) * tr, ty, Math.cos(t) * tr);
    c.lookAt(Math.sin(t) * tr * 2, ty + 1.2, Math.cos(t) * tr * 2); crown.add(c);
    const ball = new Mesh(new SphereGeometry(0.05, 18, 12), gold);
    ball.position.set(Math.sin(t) * tr * 0.99, ty - 0.07, Math.cos(t) * tr * 0.99); crown.add(ball);
    gemSpots.push({ t, r: tr + 0.06, y: ty + 0.04 });
    // Petits diamants sur chaque pointe
    const my = H0 + 0.18, mr = rad(my) * 1.01;
    const m = new Mesh(new SphereGeometry(0.045, 8, 6), diamond); outward(m, t, mr, my); crown.add(m);
  }

  /* ---------- Velours, globe et croix ---------- */
  const cap = new Mesh(new SphereGeometry(0.96, 48, 24, 0, Math.PI * 2, 0, Math.PI / 2), velvet);
  cap.scale.set(1.02, 0.82, 1.02); cap.position.y = 0.3; crown.add(cap);
  const arch = new TorusGeometry(0.97, 0.04, 12, 90, Math.PI);
  for (let k = 0; k < 2; k++) {
    const a = new Mesh(arch, gold); a.scale.set(1.02, 0.84, 1.02); a.position.y = 0.3; a.rotation.y = k * Math.PI / 2; crown.add(a);
  }
  const orb = new Mesh(new SphereGeometry(0.13, 32, 24), gold); orb.position.y = 1.2; crown.add(orb);
  const crossV = new Mesh(new BoxGeometry(0.07, 0.36, 0.07), gold); crossV.position.y = 1.47; crown.add(crossV);
  const crossH = new Mesh(new BoxGeometry(0.24, 0.07, 0.07), gold); crossH.position.y = 1.52; crown.add(crossH);
  const topGem = new Mesh(brilliant(0.06), diamond); topGem.position.set(0, 1.52, 0.04); crown.add(topGem);
  const topGemB = topGem.clone(); topGemB.position.z = -0.04; topGemB.rotation.y = Math.PI; crown.add(topGemB);
  gemSpots.push({ t: 0, r: 0.1, y: 1.52 }, { t: Math.PI, r: 0.1, y: 1.52 });
  const foot = new Mesh(new CylinderGeometry(0.06, 0.1, 0.08, 24), gold); foot.position.y = 1.08; crown.add(foot);

  crown.position.y = -0.05;

  /* ---------- Étincelles ---------- */
  const tex = (() => {
    const c = document.createElement('canvas'); c.width = c.height = 128;
    const x = c.getContext('2d'), g = x.createRadialGradient(64, 64, 0, 64, 64, 64);
    g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(0.18, 'rgba(255,240,205,.75)'); g.addColorStop(1, 'rgba(242,207,126,0)');
    x.fillStyle = g; x.fillRect(0, 0, 128, 128);
    x.globalCompositeOperation = 'lighter'; x.fillStyle = 'rgba(255,255,255,.9)';
    [[64, 2, 3, 124], [2, 64, 124, 3]].forEach(([a, b, w, h]) => {
      const lg = x.createLinearGradient(a, b, a + (w > h ? w : 0), b + (h > w ? h : 0));
      lg.addColorStop(0, 'rgba(255,255,255,0)'); lg.addColorStop(0.5, 'rgba(255,255,255,1)'); lg.addColorStop(1, 'rgba(255,255,255,0)');
      x.fillStyle = lg; x.fillRect(w > h ? a : a - 1.5, h > w ? b : b - 1.5, w, h);
    });
    const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace; return t;
  })();
  const sparks = gemSpots.map((s, i) => {
    const sp = new Sprite(new SpriteMaterial({ map: tex, blending: AdditiveBlending, depthWrite: false, transparent: true }));
    sp.position.set(Math.sin(s.t) * s.r, s.y, Math.cos(s.t) * s.r);
    sp.userData = { phase: Math.random() * 10, speed: 0.9 + Math.random() * 1.4, base: s.big ? 0.7 : 0.5, n: new Vector3(Math.sin(s.t), 0, Math.cos(s.t)) };
    if (i >= gemSpots.length - 2) sp.userData.n.set(0, 0, i % 2 ? -1 : 1);
    crown.add(sp); return sp;
  });

  // Poussière d'or en suspension
  const dust = [];
  for (let i = 0; i < 140; i++) {
    const a = Math.random() * Math.PI * 2, r = 1.5 + Math.random() * 1.4;
    dust.push(Math.sin(a) * r, -0.3 + Math.random() * 2.4, Math.cos(a) * r);
  }
  const dg = new BufferGeometry(); dg.setAttribute('position', new Float32BufferAttribute(dust, 3));
  const dustPts = new Points(dg, new PointsMaterial({ color: 0xf2cf7e, size: 0.035, map: tex, transparent: true, depthWrite: false, blending: AdditiveBlending, opacity: 0.9 }));
  scene.add(dustPts);

  /* ---------- Boucle ---------- */
  let w = 0, h = 0;
  function resize() {
    const r = host.getBoundingClientRect();
    if (!r.width || (r.width === w && r.height === h)) return;
    w = r.width; h = r.height;
    renderer.setSize(w, h, false);
    camera.aspect = w / h; camera.updateProjectionMatrix();
  }
  const tilt = { x: 0, y: 0, tx: 0, ty: 0 };
  const hero = host.closest('section') || document.body;
  hero.addEventListener('pointermove', (e) => {
    const r = hero.getBoundingClientRect();
    tilt.tx = ((e.clientY - r.top) / r.height - 0.5) * 0.25;
    tilt.ty = ((e.clientX - r.left) / r.width - 0.5) * 0.5;
  });
  hero.addEventListener('pointerleave', () => { tilt.tx = tilt.ty = 0; });

  const camDir = new Vector3(), wn = new Vector3();
  let visible = true, last = performance.now(), angle = 0.35, time = 0, raf = 0;
  function frame(now) {
    raf = 0;
    const dt = Math.min(0.05, (now - last) / 1000); last = now; time += dt;
    resize();
    if (!reduce) angle += dt * 0.55;
    tilt.x += (tilt.tx - tilt.x) * 0.05; tilt.y += (tilt.ty - tilt.y) * 0.05;
    crown.rotation.set(0.1 + tilt.x, angle + tilt.y, 0);
    crown.position.y = -0.05 + (reduce ? 0 : Math.sin(time * 1.2) * 0.05);
    dustPts.rotation.y = -time * 0.06;
    camera.getWorldDirection(camDir);
    sparks.forEach((s) => {
      const u = s.userData;
      wn.copy(u.n).applyQuaternion(crown.quaternion);
      const facing = Math.max(0, -wn.dot(camDir));
      const tw = reduce ? 0.5 : Math.pow(Math.max(0, Math.sin(time * u.speed + u.phase)), 6);
      const k = u.base * tw * facing;
      s.scale.set(k, k, 1); s.visible = k > 0.01;
    });
    renderer.render(scene, camera);
    if (!host.classList.contains('ready')) host.classList.add('ready');
    if (visible && !document.hidden && !reduce) raf = requestAnimationFrame(frame);
  }
  const kick = () => { if (!raf) { last = performance.now(); raf = requestAnimationFrame(frame); } };
  new IntersectionObserver((es) => { visible = es[0].isIntersecting; if (visible) kick(); }).observe(host);
  document.addEventListener('visibilitychange', () => { if (!document.hidden) kick(); });
  window.addEventListener('resize', () => { w = 0; kick(); });
  kick();
}
