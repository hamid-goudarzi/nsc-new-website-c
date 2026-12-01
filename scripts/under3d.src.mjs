// Source of public/assets/under3d.js: the full-screen 3D scene in the home page's "Under the street" section.
// Rebuild after editing:  npm run build:3d   (bundles this file with three.js into public/assets/under3d.js)
// Scrolling through the section flies a camera through six chapters: street, cut, storm, sanitary, water, restored.
// The excavator, dump truck, crew and site props are Blender models (blender/build_site.py -> public/assets/site3d.glb);
// they work in the cut chapter, step aside underground and come back for the restored street.
// The model is a schematic of the Kingston Road sewer separation (not to scale). What it shows comes from the project record:
// new sanitary and storm mains side by side, manholes set in pairs, catch basins and storm leads, service connections to
// every property, water services and a hydrant, then the restored street.
import * as THREE from 'three';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';

export function mount(root) {
  const stage = root.querySelector('.uw-pin'), cv = root.querySelector('canvas');
  const small = matchMedia('(max-width: 760px)').matches;
  const renderer = new THREE.WebGLRenderer({ canvas: cv, antialias: !small, alpha: false, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(small ? 1.5 : 2, devicePixelRatio || 1));
  root.classList.add('live');   // from here the section is tall and the stage is pinned (see .uw.live in home.css)

  const PALE = new THREE.Color(0xa3a9b6), DEEP = new THREE.Color(0x070a10), bg = new THREE.Color();
  const scene = new THREE.Scene();
  scene.background = bg; scene.fog = new THREE.Fog(0xa3a9b6, 60, 240);
  const cam = new THREE.PerspectiveCamera(34, 1, .4, 600);
  const hemi = new THREE.HemisphereLight(0xdfe8ff, 0x05070b, 1.25); scene.add(hemi);
  const sun = new THREE.DirectionalLight(0xffffff, 2.1); sun.position.set(30, 60, 25); scene.add(sun);
  const rim = new THREE.DirectionalLight(0x4f86ff, 1.2); rim.position.set(-40, 10, -30); scene.add(rim);

  // layers: every material belongs to one layer so a layer can be dimmed or lit as a whole
  const layers = { soil: [], surface: [], sanitary: [], storm: [], water: [], site: [], trench: [] };
  const dim = { soil: 1, surface: 1, sanitary: 1, storm: 1, water: 1, site: 0, trench: 0 }, dimTo = { ...dim };
  const grow = [];   // pipes and manholes that extend as the street is cut open
  const world = new THREE.Group(); scene.add(world);
  // "solid" look: at the start and the end the street is a closed, pale model; underground it turns to dark glass
  const mat = (layer, color, opacity = 1, extra = {}, solidColor = null) => {
    const m = new THREE.MeshStandardMaterial({ color, transparent: true, opacity, roughness: .55, metalness: .08, ...extra });
    m.userData.base = opacity; m.userData.c0 = new THREE.Color(color); m.userData.c1 = solidColor != null ? new THREE.Color(solidColor) : null;
    layers[layer].push(m); return m;
  };
  const lineMat = (layer, color, opacity = 1) => { const m = new THREE.LineBasicMaterial({ color, transparent: true, opacity }); m.userData.base = opacity; m.userData.line = true; layers[layer].push(m); return m; };
  function box(layer, w, h, d, x, y, z, color, opacity, edge, edgeOpacity = .9, extra = {}, solidColor = null) {
    const g = new THREE.BoxGeometry(w, h, d), m = new THREE.Mesh(g, mat(layer, color, opacity, extra, solidColor)); m.position.set(x, y, z); world.add(m);
    if (edge != null) { const e = new THREE.LineSegments(new THREE.EdgesGeometry(g), lineMat(layer, edge, edgeOpacity)); e.position.copy(m.position); world.add(e); }
    return m;
  }
  const UP = new THREE.Vector3(0, 1, 0);
  function pipe(layer, a, b, r, material, delay = 0, seg = 28, glow = 0) {
    const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b), len = A.distanceTo(B);
    const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, len, seg, 1), material);
    m.position.copy(A).add(B).multiplyScalar(.5); m.quaternion.setFromUnitVectors(UP, B.clone().sub(A).normalize()); world.add(m);
    grow.push({ m, delay });
    if (glow) {   // soft halo around a main: a wider, see-through shell that adds light
      const gm = new THREE.MeshBasicMaterial({ color: glow, transparent: true, opacity: .13, blending: THREE.AdditiveBlending, depthWrite: false });
      gm.userData.base = .13; gm.userData.glow = true; layers[layer].push(gm);
      const s = new THREE.Mesh(new THREE.CylinderGeometry(r * 2.3, r * 2.3, len, 20, 1, true), gm); s.position.copy(m.position); s.quaternion.copy(m.quaternion); world.add(s);
      grow.push({ m: s, delay });
    }
    return m;
  }
  const L = 68, H = L / 2;

  // ground block (cut away so the pipes show) and the street on top
  const S = { depthWrite: false };
  const soil = box('soil', L, 7.2, 13, 0, -3.75, 0, 0x0b1322, .3, 0x3d5c92, .7, { depthWrite: false, roughness: 1 }, 0x6b7689); soil.renderOrder = -2;
  // road: laid in strips round the trench, so the piece over the trench (the lid) can be lifted out while the work is on.
  // TRENCH is where blender/build_site.py puts the open cut: x from, x to, z from, z to (scene units).
  const TRENCH = [-19.7, -11.65, .66, 2.24], [tx0, tx1, tz0, tz1] = TRENCH;
  const road = (x0, x1, z0, z1) => box('surface', x1 - x0, .3, z1 - z0, (x0 + x1) / 2, 0, (z0 + z1) / 2, 0x1c222d, .5, null, 0, S, 0x3a404b);
  road(-H, H, -4, tz0); road(-H, H, tz1, 4); road(-H, tx0, tz0, tz1); road(tx1, H, tz0, tz1);
  const lid = road(tx0, tx1, tz0, tz1);
  world.add(new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(L, .3, 8)), lineMat('surface', 0x6f86b3, .8)));
  for (const s of [-1, 1]) {
    box('surface', L, .42, 2, 0, .06, s * 5, 0x566070, .62, 0x8ea3c8, .7, S, 0xcdd3de);                           // sidewalk
    box('surface', L, .22, 10, 0, .04, s * 11, 0x0f1620, .5, 0x2c3d5e, .6, S, 0xdde2ea);                           // lots
    for (const x of [-25, -8.5, 8.5, 25]) box('surface', 10, 3, 6.4, x, 1.65, s * 11.4, 0x141b27, .42, 0x8198c6, .5, S, 0xf3f5f9);   // houses as plain massing
  }
  for (let x = -H + 2.5; x < H; x += 5) box('surface', 2.2, .02, .16, x, .17, 0, 0xe6ebf3, .9, null, 0, S);   // centre line
  const grid = new THREE.GridHelper(520, 104, 0x8fa3c4, 0x8fa3c4); grid.position.y = -7.5; grid.material.transparent = true; grid.material.opacity = .16; grid.material.depthWrite = false; scene.add(grid);

  // mains: storm and sanitary side by side, on a slight grade
  // colour code: sanitary red, storm green, water blue
  const mSan = mat('sanitary', 0xe5483b, 1, { emissive: 0x8a1a14, roughness: .38 });
  const mStorm = mat('storm', 0x2fbf6a, 1, { emissive: 0x11733a, roughness: .35 });
  const mWater = mat('water', 0x2f8bff, 1, { emissive: 0x124aa8, roughness: .3 });
  const mMhS = mat('sanitary', 0xb9c0cb, .96, { roughness: .9 }), mMhT = mat('storm', 0xb9c0cb, .96, { roughness: .9 });
  const sanY = x => -5 + (x + H) * .006, stY = x => -3.75 + (x + H) * .006, sanZ = -1.45, stZ = 1.45;
  pipe('sanitary', [-H, sanY(-H), sanZ], [H, sanY(H), sanZ], .44, mSan, .2, 28, 0xff5a4a);
  pipe('storm', [-H, stY(-H), stZ], [H, stY(H), stZ], .58, mStorm, 0, 28, 0x39e07f);
  // manholes in pairs, with lids in the road
  for (const x of [-21, 0, 21]) {
    for (const [layer, z, y0, mm, ring] of [['sanitary', sanZ, sanY(x) - .5, mMhS, 0xe5483b], ['storm', stZ, stY(x) - .6, mMhT, 0x2fbf6a]]) {
      const h = .12 - y0, c = new THREE.Mesh(new THREE.CylinderGeometry(.7, .95, h, 32), mm); c.position.set(x, y0 + h / 2, z); world.add(c); grow.push({ m: c, delay: .9 });
      const lid = new THREE.Mesh(new THREE.CylinderGeometry(.62, .62, .08, 32), mat('surface', 0x0a0d13, 1)); lid.position.set(x, .2, z); world.add(lid);
      const tr = new THREE.Mesh(new THREE.TorusGeometry(.66, .05, 10, 40), mat(layer, ring, 1, { emissive: ring, emissiveIntensity: .5 })); tr.rotation.x = Math.PI / 2; tr.position.set(x, .25, z); world.add(tr);
    }
  }
  // catch basins at the curb with storm leads
  const CBZ = 2.5, SVZ = 2.5;   // where the storm lead and the sanitary services turn, clear of the storm and water mains
  for (const [x, s] of [[-12, 1], [-12, -1], [12, 1], [12, -1]]) {
    box('storm', .95, 1.3, .95, x, -.52, s * 3.6, 0xb9c0cb, .96, null, 0, { roughness: .9 });   // bottom stays above the water main
    box('storm', .8, .04, .6, x, .18, s * 3.6, 0x0a0d13, 1, 0x2fbf6a, 1);
    if (s > 0) {   // water-main side: out of the basin above the water main, then down to the storm main (no pipe passes through another)
      pipe('storm', [x, -.8, 3.3], [x, -.86, CBZ], .2, mStorm, 1.3, 16);
      pipe('storm', [x, -.86, CBZ], [x, stY(x), stZ], .2, mStorm, 1.35, 16);
    } else pipe('storm', [x, -.8, -3.3], [x, stY(x), stZ], .2, mStorm, 1.3, 16);
  }
  // sanitary and storm service connections to every property
  for (const s of [-1, 1]) for (const x of [-25, -8.5, 8.5, 25]) {
    if (s > 0) {   // crossing side: nearly level under the storm main, then up to the property line
      pipe('sanitary', [x - 1.2, sanY(x), sanZ], [x - 1.2, sanY(x) + .04, SVZ], .16, mSan, 1.5, 14);
      pipe('sanitary', [x - 1.2, sanY(x) + .04, SVZ], [x - 1.2, -1.7, s * 6.3], .16, mSan, 1.55, 14);
    } else pipe('sanitary', [x - 1.2, sanY(x), sanZ], [x - 1.2, -1.7, s * 6.3], .16, mSan, 1.5, 14);
    pipe('storm', [x + 1.2, stY(x), stZ], [x + 1.2, -1.5, s * 6.3], .16, mStorm, 1.6, 14);
    pipe('water', [x + 2.6, -1.55, 3.1], [x + 2.6, -1.25, s * 6.3], .09, mWater, 1.9, 10);
  }
  // water main, services and the hydrant
  const TI = 30;   // the two watermain tie-ins: new main between them, existing main beyond
  pipe('water', [-TI, -1.55, 3.1], [TI, -1.55, 3.1], .24, mWater, .5, 20, 0x4f9dff);
  pipe('water', [-16, -1.55, 3.1], [-16, -1.55, 5], .12, mWater, 1.9, 14);
  pipe('water', [-16, -1.55, 5], [-16, .3, 5], .12, mWater, 2, 14);
  // fire hydrant on the sidewalk: yellow dry-barrel hydrant with base flange, barrel, bonnet, operating nut,
  // two hose nozzles and a pumper nozzle facing the street
  {
    const Y = 0xffc233, hy = new THREE.Group(); hy.position.set(-16, .27, 5); world.add(hy);
    const mBody = mat('water', Y, 1, { emissive: 0x6e4d00, roughness: .38, metalness: .08 });
    const mDark = mat('water', 0xf0b41f, 1, { emissive: 0x4a3300, roughness: .45, metalness: .12 });
    const prof = [[0, 0], [.3, 0], [.3, .05], [.24, .06], [.24, .1], [.18, .12], [.17, .7], [.235, .715], [.235, .78], [.2, .8], [.19, .86], [.16, .93], [.1, .98], [.06, 1], [0, 1]].map(([r, y]) => new THREE.Vector2(r, y));
    hy.add(new THREE.Mesh(new THREE.LatheGeometry(prof, 28), mBody));
    const part = (g, m, x, y, z, rx = 0, rz = 0) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); o.rotation.set(rx, 0, rz); hy.add(o); return o; };
    part(new THREE.CylinderGeometry(.055, .065, .09, 5), mDark, 0, 1.04, 0);                 // operating nut
    for (const [r, y] of [[.27, .07], [.215, .79]]) for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; part(new THREE.CylinderGeometry(.018, .018, .035, 6), mDark, Math.cos(a) * r, y, Math.sin(a) * r); }   // flange bolts
    // nozzles point along the hydrant's own axes; the group is turned so the pumper faces the road
    for (const s of [-1, 1]) {                                                                    // hose nozzles, left and right
      part(new THREE.CylinderGeometry(.065, .075, .16, 16), mBody, s * .22, .56, 0, 0, Math.PI / 2);
      part(new THREE.CylinderGeometry(.085, .085, .05, 16), mDark, s * .32, .56, 0, 0, Math.PI / 2);
      part(new THREE.CylinderGeometry(.03, .03, .05, 5), mDark, s * .37, .56, 0, 0, Math.PI / 2);
    }
    part(new THREE.CylinderGeometry(.1, .11, .16, 18), mBody, 0, .46, -.23, Math.PI / 2);      // pumper nozzle
    part(new THREE.CylinderGeometry(.12, .12, .06, 18), mDark, 0, .46, -.33, Math.PI / 2);
    part(new THREE.CylinderGeometry(.04, .04, .06, 5), mDark, 0, .46, -.39, Math.PI / 2);
    hy.rotation.y = -Math.PI / 5; hy.scale.setScalar(1.2);
  }

  // fittings: pipe joints, service wyes and saddles, valves, a hydrant tee with thrust block, tie-ins and
  // inspection chambers at the property line (standard sewer and watermain details, drawn schematically)
  {
    const X = new THREE.Vector3(1, 0, 0), V = (...a) => new THREE.Vector3(...a);
    const fm = (layer, c, e, o = {}) => mat(layer, c, 1, { emissive: e, roughness: .4, metalness: .35, ...o });
    const fSan = fm('sanitary', 0xff8a7e, 0x8a1a14), fStorm = fm('storm', 0x7ff0a8, 0x11733a), fWat = fm('water', 0x9cc6ff, 0x124aa8);
    const iron = fm('water', 0x3b4d6e, 0x0d1a33, { metalness: .55, roughness: .35 }), brass = fm('water', 0xe0ad52, 0x5a3a08, { metalness: .6, roughness: .3 });
    const cap = mat('surface', 0x0a0d13, 1), conc = mat('water', 0x9aa3b0, .95, { roughness: .95 });
    const ironS = fm('sanitary', 0x4a3a3c, 0x220c0a, { metalness: .4 }), ironT = fm('storm', 0x34463c, 0x0a2214, { metalness: .4 });
    // a short cylinder centred at p, along direction d
    const cyl = (r, len, m, p, d = UP, delay = 2, seg = 18) => {
      const o = new THREE.Mesh(new THREE.CylinderGeometry(r, r, len, seg), m); o.position.copy(p); o.quaternion.setFromUnitVectors(UP, d.clone().normalize()); world.add(o); grow.push({ m: o, delay }); return o;
    };
    // vertical riser from y0 up to the surface, with a lid
    const riser = (x, y0, z, r, m, top, delay) => { cyl(r, top - y0, m, V(x, (top + y0) / 2, z), UP, delay, 14); cyl(r * 1.35, .05, cap, V(x, top + .03, z), UP, delay, 20); };
    const old = mat('water', 0x6b7689, .75, { roughness: .8 });   // existing pipe the new work ties into
    const oldS = mat('sanitary', 0x6b7689, .75, { roughness: .8 }), oldT = mat('storm', 0x6b7689, .75, { roughness: .8 });
    const layer2 = m => m === fSan ? 'sanitary' : 'storm';
    // bell joints along the mains (one every pipe length), clear of the manholes
    const near = x => [-21, 0, 21].some(m => Math.abs(x - m) < 1.2);
    for (let x = -H + 2.25; x < H; x += 4.5) if (!near(x)) { cyl(.5, .16, fSan, V(x, sanY(x), sanZ), X, .3); cyl(.66, .18, fStorm, V(x, stY(x), stZ), X, .1); }
    for (let x = -TI + 3; x < TI; x += 6) if (Math.abs(x + 16) > .8) cyl(.3, .12, fWat, V(x, -1.55, 3.1), X, .6, 16);
    // sewer services: wye fitting on the main, then an inspection chamber at the property line
    for (const s of [-1, 1]) for (const x of [-25, -8.5, 8.5, 25]) {
      for (const [m, iron2, xx, y0, z0, y1, rMain, delay] of [[fSan, ironS, x - 1.2, sanY(x), sanZ, -1.7, .44, 1.5], [fStorm, ironT, x + 1.2, stY(x), stZ, -1.5, .58, 1.6]]) {
        const A0 = V(xx, y0, z0), B = V(xx, y1, s * 6.3);
        const turn = m === fSan && s > 0 ? V(xx, y0 + .04, SVZ) : null;        // sanitary service that passes under the storm main
        const d0 = (turn || B).clone().sub(A0).normalize(), A = turn || A0, d = B.clone().sub(A).normalize();
        cyl(rMain * 1.12, .62, m, A0, X, delay);                              // wye sleeve on the main
        cyl(.22, .55, m, A0.clone().addScaledVector(d0, rMain + .2), d0, delay); // wye branch
        if (turn) { const el = new THREE.Mesh(new THREE.SphereGeometry(.2, 16, 12), m); el.position.copy(turn); world.add(el); grow.push({ m: el, delay: delay + .05 }); }   // bend
        cyl(.2, .14, m, A.clone().lerp(B, .55), d, delay + .2);               // joint on the service
        riser(xx, y1, s * 6.3, .14, iron2, .17, delay + .3);                  // inspection chamber riser at the property line
        cyl(.21, .16, m, A.clone().lerp(B, .22), d, delay + .1);              // 45° bend after the wye
        cyl(.2, .16, m, A.clone().lerp(B, .8), d, delay + .2);                // joint
        cyl(.23, .42, m, B, d, delay + .3);                                   // inspection tee at the property line
        cyl(.19, .3, m, V(xx, y1 + .25, s * 6.3), UP, delay + .3);            // riser fitting on the tee
        const C = B.clone().add(V(0, .12, s * .38)), E = V(xx, y1 + .3, s * 8.1);
        cyl(.21, .2, iron2, C, V(0, 0, s), delay + .4);                       // flexible coupling to the existing building sewer
        pipe(layer2(m), [C.x, C.y, C.z], [E.x, E.y, E.z], .14, m === fSan ? oldS : oldT, delay + .4, 14);   // existing building sewer (grey)
      }
      // water service: tapping saddle and corporation stop at the main, curb stop and service box at the property line
      const A = V(x + 2.6, -1.55, 3.1), B = V(x + 2.6, -1.25, s * 6.3), d = B.clone().sub(A).normalize();
      cyl(.31, .3, fWat, A, X, 1.9, 16);
      cyl(.075, .2, brass, A.clone().addScaledVector(d, .38), d, 1.9, 10);
      const cs = A.clone().lerp(B, (s * 5.7 - 3.1) / (s * 6.3 - 3.1));
      cyl(.09, .2, brass, cs, d, 2, 10);
      riser(cs.x, cs.y, cs.z, .05, iron, s > 0 ? .29 : .29, 2.1);
      cyl(.1, .18, brass, B, d, 2.1, 10);                                     // compression coupling to the existing private service
      pipe('water', [B.x, B.y, B.z], [B.x, B.y + .1, s * 8.1], .08, old, 2.2, 10);  // existing private water service (grey)
      cyl(.095, .14, brass, A.clone().lerp(B, .5), d, 2, 10);                   // joint on the new service
    }
    // hydrant lead: tee on the main, concrete thrust block behind it, gate valve with valve box, bend under the hydrant
    cyl(.31, .55, fWat, V(-16, -1.55, 3.1), X, 1.8);
    cyl(.17, .42, fWat, V(-16, -1.55, 3.38), V(0, 0, 1), 1.8);
    const tb = new THREE.Mesh(new THREE.BoxGeometry(.9, .7, .45), conc); tb.position.set(-16, -1.55, 2.6); world.add(tb); grow.push({ m: tb, delay: 1.8 });
    const gv = (x, y, z, along, r, top, delay) => {        // gate valve: body, bonnet, then a valve box up to the surface
      cyl(r, r * 3, iron, V(x, y, z), along, delay); cyl(r * .75, r * 1.6, iron, V(x, y + r * 1.3, z), UP, delay);
      riser(x, y + r * 2.1, z, .13, iron, top, delay + .1);
    };
    gv(-16, -1.55, 4.15, V(0, 0, 1), .17, .29, 1.95);
    const el = new THREE.Mesh(new THREE.SphereGeometry(.17, 16, 12), fWat); el.position.set(-16, -1.55, 5); world.add(el); grow.push({ m: el, delay: 2 });
    // manholes: precast barrel joints, cone top, grade rings, ladder rungs and a frame under the lid
    for (const x of [-21, 0, 21]) for (const [layer, z, y0, ring] of [['sanitary', sanZ, sanY(x) - .5, 0xe5483b], ['storm', stZ, stY(x) - .6, 0x2fbf6a]]) {
      const jm = fm(layer, 0xd7dce4, 0x1a1f28, { metalness: .1, roughness: .8 }), rung = fm(layer, 0xf2f4f8, 0x30343c, { metalness: .7 });
      const top = .12, h = top - y0, rAt = y => .95 - (.25 * (y - y0) / h);
      for (let y = y0 + 1.1; y < top - .9; y += 1.1) cyl(rAt(y) + .05, .07, jm, V(x, y, z), UP, .9, 32);      // barrel section joints
      cyl(.74, .5, jm, V(x, top - .55, z), UP, .95, 32);                                                     // cone / top section
      for (const dy of [-.22, -.12]) cyl(.68, .06, jm, V(x, top + dy, z), UP, 1, 32);                        // grade rings
      for (let y = y0 + .5; y < top - .4; y += .38) {                                                         // ladder rungs on the inside wall
        const r = new THREE.Mesh(new THREE.TorusGeometry(.13, .018, 6, 14, Math.PI), rung); r.position.set(x - .55, y, z); r.rotation.set(0, Math.PI / 2, 0); world.add(r); grow.push({ m: r, delay: 1 });
      }
      const bench = new THREE.Mesh(new THREE.CylinderGeometry(.9, .95, .3, 32), jm); bench.position.set(x, y0 + .2, z); world.add(bench); grow.push({ m: bench, delay: .9 });   // concrete benching
    }
    // catch basins: frame and grate, sump, and a hooded outlet to the storm lead
    for (const [x, s] of [[-12, 1], [-12, -1], [12, 1], [12, -1]]) {
      const cb = fm('storm', 0xd7dce4, 0x1a1f28, { metalness: .1, roughness: .8 });
      cyl(.5, .06, cb, V(x, .1, s * 3.6), UP, 1.2, 4).rotation.y = Math.PI / 4;
      for (let i = -2; i <= 2; i++) { const b = new THREE.Mesh(new THREE.BoxGeometry(.05, .05, .55), fStorm); b.position.set(x + i * .13, .22, s * 3.6); world.add(b); grow.push({ m: b, delay: 1.2 }); }   // grate bars
      if (s > 0) { const el = new THREE.Mesh(new THREE.SphereGeometry(.22, 16, 12), fStorm); el.position.set(x, -.86, CBZ); world.add(el); grow.push({ m: el, delay: 1.35 }); }
      const hood = new THREE.Mesh(new THREE.TorusGeometry(.16, .06, 8, 16, Math.PI), fStorm); hood.position.set(x, -.8, s * (3.6 - .38)); hood.rotation.set(0, Math.PI / 2, Math.PI); world.add(hood); grow.push({ m: hood, delay: 1.3 });
    }
    // tie-ins: gate valve on the new main, a coupling, then the existing main (grey) beyond
    for (const s of [-1, 1]) {
      gv(s * (TI - 1.2), -1.55, 3.1, X, .3, .17, .7);
      cyl(.34, .4, iron, V(s * TI, -1.55, 3.1), X, .7);
      pipe('water', [s * TI, -1.55, 3.1], [s * H, -1.55, 3.1], .22, old, .6, 18);
    }
  }

  // soft round sprite for particles
  const dot = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'), g = x.createRadialGradient(32, 32, 0, 32, 32, 32); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.35, 'rgba(255,255,255,.55)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
  // drifting dust
  const nDust = small ? 260 : 700, dp = new Float32Array(nDust * 3);
  for (let i = 0; i < nDust; i++) { dp[i * 3] = (Math.random() - .5) * 110; dp[i * 3 + 1] = -9 + Math.random() * 26; dp[i * 3 + 2] = (Math.random() - .5) * 60; }
  const dustG = new THREE.BufferGeometry(); dustG.setAttribute('position', new THREE.BufferAttribute(dp, 3));
  const dustM = new THREE.PointsMaterial({ map: dot, size: .34, transparent: true, opacity: .5, depthWrite: false, color: 0xffffff, sizeAttenuation: true });
  const dust = new THREE.Points(dustG, dustM); scene.add(dust);
  // flow: bright beads running along each main
  const flows = [['storm', 0x9dffc4, x => stY(x), stZ, .05, .58], ['sanitary', 0xffb0a8, x => sanY(x), sanZ, .04, .44], ['water', 0xb5d6ff, () => -1.55, 3.1, .07, .24]].map(([layer, color, fy, z, speed, r]) => {
    const n = 16, pos = new Float32Array(n * 3), g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    const m = new THREE.PointsMaterial({ map: dot, size: r * 3.4, transparent: true, opacity: .95, depthWrite: false, depthTest: false, color, blending: THREE.AdditiveBlending });
    m.userData.base = .95; m.userData.flow = true; layers[layer].push(m);
    const p = new THREE.Points(g, m); p.frustumCulled = false; world.add(p); return { pos, g, n, fy, z, speed };
  });

  // crew and machines: Blender models with named moving parts. The scene never waits for the file, and runs as before without it.
  const RAD = Math.PI / 180, XA = new THREE.Vector3(1, 0, 0), qa = new THREE.Quaternion(), pa = new THREE.Vector3(), pb = new THREE.Vector3();
  let site = null;
  if (root.dataset.models) new GLTFLoader().load(new URL(root.dataset.models, document.baseURI).href, g => {
    const n = name => g.scene.getObjectByName(name), seen = new Set();
    g.scene.traverse(o => {
      if (!o.isMesh) return;
      const m = o.material; if (seen.has(m)) return; seen.add(m);
      m.userData.base = m.opacity; m.userData.glass = m.opacity < 1; m.transparent = true; m.opacity = 0;
      if (m.map) { m.polygonOffset = true; m.polygonOffsetFactor = -2; m.polygonOffsetUnits = -2; m.map.anisotropy = 4; }   // the NSC sticker sits on top of the paint
      layers[m.name.startsWith('trench') ? 'trench' : 'site'].push(m);
    });
    const rams = []; g.scene.traverse(o => { if (o.name.startsWith('ramA_')) rams.push([o, n('ramB_' + o.name.slice(5))]); });
    const person = k => ({ torso: n(`crew_${k}_torso`), l: n(`crew_${k}_armL`), r: n(`crew_${k}_armR`) });
    site = {
      g: g.scene, rams, house: n('ex_house'), boom: n('ex_boom'), stick: n('ex_stick'), bucket: n('ex_bucket'), dug: n('ex_load'),
      truck: n('truck'), load: n('tr_load'), axles: ['f', 'r1', 'r2'].map(k => n('tr_axle_' + k)),
      away: ['cones', 'tape', 'barricade_1', 'barricade_2', 'pipe_length', 'crew_flagger_a', 'crew_flagger_b', 'car_1', 'car_2', 'car_3'].map(n),
      spotter: person('spotter'), labourer: person('labourer'), pipeA: person('pipe_a'), pipeB: person('pipe_b'), operator: person('operator'),
      flagA: person('flagger_a'), flagB: person('flagger_b'), padA: n('paddle_a'), padB: n('paddle_b'), cars: [1, 2, 3].map(k => n('car_' + k)),
      trench: n('trench'), tops: n('site').children.slice(),
      pose: [0, 20, -80, 20], fill: 0,
    };
    site.x0 = site.truck.position.x; g.scene.visible = false; world.add(g.scene);
  }, undefined, () => {});
  // one dig cycle: [time 0..1, house swing, boom, stick, bucket] in degrees. Reach, dig, curl, lift, tuck, swing round to the
  // truck behind, tip, swing back. The swing goes over the closed side of the road, never over the open traffic lane, and the
  // reach stops short of the shored trench where the pipe layers work: nobody is ever inside the bucket's swing.
  const SWING = 180, CYCLE = 11, DIG = [[0, 0, 30, -100, 38], [.18, 0, -4, -98, 10], [.27, 0, 8, -110, -62], [.38, 0, 56, -136, -80], [.56, SWING, 58, -136, -80],
    [.63, SWING, 58, -118, 25], [.7, SWING, 58, -118, 25], [.76, SWING, 58, -134, 30], [.93, 0, 48, -126, 34], [1, 0, 30, -100, 38]];
  // one-lane traffic past the work, taken in turns: [first car goes, second follows, the car held at the other end goes], in seconds
  const TRAFFIC = 18, sm = f => { f = cl(f); return f * f * (3 - 2 * f) }, laneZ = x => 1.8 - 3.6 * sm((x + 27.8) / 5.3) + 3.6 * sm((x - 8.5) / 5.5);
  const start = f => { f = cl(f); return f < .2 ? 2.5 * f * f / .9 : (f - .1) / .9 }, stop = f => 1 - start(1 - f);   // pull away from rest / roll to a stop
  const PARKED = [0, 28, -138, -60];
  function crew(t, dt, working) {
    const s = site, k = Math.min(1, dt * 4), u = (t / CYCLE) % 1;
    // excavator
    let want = PARKED;
    if (working) { let i = 0; while (DIG[i + 1][0] < u) i++; const a = DIG[i], b = DIG[i + 1], f = (u - a[0]) / (b[0] - a[0]), e = f * f * (3 - 2 * f); want = [1, 2, 3, 4].map(j => a[j] + (b[j] - a[j]) * e); }
    for (let j = 0; j < 4; j++) s.pose[j] += (want[j] - s.pose[j]) * k;
    s.house.rotation.y = s.pose[0] * RAD; s.boom.rotation.z = s.pose[1] * RAD; s.stick.rotation.z = s.pose[2] * RAD; s.bucket.rotation.z = s.pose[3] * RAD;
    s.dug.visible = working && u > .24 && u < .61;
    // truck: fills a little with every bucket; on the restored street it pulls away with a full box
    const full = working ? (Math.floor(t / CYCLE) % 5 + (u > .61 ? 1 : 0)) / 5 : 1;
    s.fill += (full - s.fill) * k; s.load.scale.y = .2 + .8 * s.fill; s.load.visible = s.fill > .04;
    const gone = working ? 0 : 23 * dwell(cl((performance.now() - entered) / 1000 / 10 - .15)), turn = -gone / .52;
    s.truck.position.x = s.x0 + gone; for (const a of s.axles) a.rotation.z = turn;
    for (const o of s.away) o.visible = working;
    // crew: spotter signals, labourer shovels, pipe layers ready the next length, operator on the levers
    const w = working ? 1 : 0, set = (o, a) => { o.rotation.z += (a - o.rotation.z) * k };
    set(s.spotter.r, w * (2.55 + Math.sin(t * 3.1) * .32)); set(s.spotter.l, w * .15);
    set(s.labourer.torso, -w * (.3 + Math.sin(t * 2.1) * .16)); set(s.labourer.r, w * (.75 + Math.sin(t * 2.1 + .6) * .4)); set(s.labourer.l, w * (.9 + Math.sin(t * 2.1 + .6) * .3));
    set(s.pipeA.torso, -w * (.42 + Math.sin(t * 1.2) * .1)); set(s.pipeA.l, w * .9); set(s.pipeA.r, w * .9);
    set(s.pipeB.l, w * (.25 + Math.sin(t * 1.5) * .12)); set(s.pipeB.r, w * (1.1 + Math.sin(t * 1.5) * .2));
    set(s.operator.l, 1.1 + Math.sin(t * 2.3) * .08 * w); set(s.operator.r, 1.1 + Math.cos(t * 1.9) * .08 * w);
    // traffic: flagger A lets two cars through, then holds; flagger B lets the waiting car through the other way
    if (working) {
      const T = t % TRAFFIC, aGo = T < 8.6, bGo = T > 9.3 && T < 16.4;
      s.padA.rotation.y += ((aGo ? Math.PI : 0) - s.padA.rotation.y) * k; s.padB.rotation.y += ((bGo ? Math.PI : 0) - s.padB.rotation.y) * k;
      set(s.flagA.l, aGo ? .12 : 1.5); set(s.flagB.l, bGo ? .12 : 1.5);
      const xs = [T < 7.5 ? -28.5 + 58.5 * start(T / 7.5) : T > 11.5 ? -31.6 + 3.1 * stop((T - 11.5) / 2) : 99,
        T > 2 && T < 9 ? -31.6 + 61.6 * (T - 2) / 7 : 99,
        T < 1.5 || T > 16 ? 99 : T < 4 ? 30 - 12.5 * stop((T - 1.5) / 2.5) : T < 9.6 ? 17.5 : 17.5 - 49.1 * start((T - 9.6) / 6.4)];
      s.cars.forEach((c, i) => {
        const x = xs[i], show = cl((x + 31.6) / 2.4) * cl((30 - x) / 2.4); c.visible = show > .02; if (!c.visible) return;
        c.position.x = x; c.scale.setScalar(Math.max(.05, show));
        if (i < 2) { c.position.z = laneZ(x); c.rotation.y = Math.atan(-(laneZ(x + .2) - laneZ(x - .2)) / .4); }
      });
    }
    // hydraulic cylinders: each half points at the other's pin
    s.g.updateMatrixWorld(true);
    for (const [a, b] of s.rams) {
      a.getWorldPosition(pa); b.getWorldPosition(pb);
      a.parent.getWorldQuaternion(qa).invert(); a.quaternion.setFromUnitVectors(XA, v.copy(pb).sub(pa).normalize().applyQuaternion(qa));
      b.parent.getWorldQuaternion(qa).invert(); b.quaternion.setFromUnitVectors(XA, v.copy(pa).sub(pb).normalize().applyQuaternion(qa));
    }
  }

  // camera: six key views, one per chapter; scrolling moves between them
  // [position, look-at, wide shot?]
  const KEYS = [
    [[40, 46, 64], [0, -1, 0], 1],
    [[-48, 7, 21], [-10, -3, 0], 0],
    [[-23, -1.1, 11.5], [-8, -3.6, 1.45], 0],
    [[41, -1.6, 9.5], [8, -4.4, -1], 0],
    [[-6.5, 2.2, 14], [-15, -.6, 4.4], 0],
    [[-36, 42, 60], [0, -1, 0], 1],
  ];
  const N = KEYS.length - 1;
  // what each chapter shows: [solid street, surface, sanitary, storm, water, crew and machines, shored trench]
  // The trench stays open (faintly, so the pipes read) from the cut until the street is restored.
  const SHOW = [[1, 1, 1, 1, 1, 0, 0], [0, .55, 1, 1, 1, 1, 1], [0, .22, .08, 1, .08, 0, .1], [0, .22, 1, .08, .08, 0, .1], [0, .3, .08, .08, 1, 0, .1], [1, 1, 1, 1, 1, 1, 0]];
  let posCurve, tgtCurve, W = 1, Hh = 1;
  function size() {
    W = stage.clientWidth; Hh = stage.clientHeight; if (!W || !Hh) return;
    renderer.setSize(W, Hh, false); cam.aspect = W / Hh; cam.fov = cam.aspect < .9 ? 54 : 34;
    if (cam.aspect > 1.2) cam.setViewOffset(W, Hh, -W * .09, Hh * .035, W, Hh); else cam.clearViewOffset();
    const wide = cam.aspect < .9 ? 1.95 : cam.aspect < 1.5 ? 1.22 : 1, near = cam.aspect < .9 ? 1.25 : 1;
    const P = [], T = [];
    for (const [p, t, w] of KEYS) { const tv = new THREE.Vector3(...t), pv = new THREE.Vector3(...p).sub(tv).multiplyScalar(w ? wide : near).add(tv); P.push(pv); T.push(tv); }
    cam.updateProjectionMatrix();
    posCurve = new THREE.CatmullRomCurve3(P, false, 'centripetal'); tgtCurve = new THREE.CatmullRomCurve3(T, false, 'centripetal');
  }
  new ResizeObserver(size).observe(stage); size();

  // page text: captions (one per chapter), labels pinned to points on the model, the chapter rail and the counter
  const caps = [...root.querySelectorAll('.uw-caps > li')], rail = [...root.querySelectorAll('.uw-rail button')], count = root.querySelector('.uw-count b');
  const labels = [...root.querySelectorAll('.uw-labels [data-at]')].map(el => ({ el, p: new THREE.Vector3(...el.dataset.at.split(',').map(Number)), ch: +el.dataset.ch }));
  const GLYPHS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789/+·';
  function decode(el) {   // the heading resolves letter by letter
    const txt = el.dataset.t || (el.dataset.t = el.textContent), t1 = performance.now(), dur = 520;
    el.setAttribute('aria-label', txt);
    const step = now => { const k = Math.min(1, (now - t1) / dur), n = Math.floor(k * txt.length); let s = txt.slice(0, n); for (let i = n; i < txt.length; i++) s += txt[i] === ' ' ? ' ' : GLYPHS[(Math.random() * GLYPHS.length) | 0]; el.textContent = k < 1 ? s : txt; if (k < 1 && el.dataset.run === String(t1)) requestAnimationFrame(step); else if (k >= 1) el.textContent = txt; };
    el.dataset.run = String(t1); requestAnimationFrame(step);
  }
  let chapter = -1, entered = 0;
  function setChapter(i) {
    if (i === chapter) return; chapter = i;
    caps.forEach((c, n) => { const on = n === i; c.classList.toggle('on', on); if (on) { const h = c.querySelector('h2,h3'); if (h) decode(h); } });
    rail.forEach((b, n) => { b.classList.toggle('on', n === i); if (n === i) b.setAttribute('aria-current', 'step'); else b.removeAttribute('aria-current'); });
    if (count) count.textContent = String(i + 1).padStart(2, '0');
    labels.forEach(l => l.el.classList.toggle('off', l.ch !== i));
    const s = SHOW[i]; solidTo = s[0]; dimTo.surface = s[1]; dimTo.sanitary = s[2]; dimTo.storm = s[3]; dimTo.water = s[4]; dimTo.site = s[5]; dimTo.trench = s[6]; entered = performance.now();
  }
  const scrollToChapter = i => { const top = root.getBoundingClientRect().top + scrollY + (i / N) * (root.offsetHeight - innerHeight) + 2; if (typeof lenis !== 'undefined' && lenis) lenis.scrollTo(top, { duration: 1.3 }); else scrollTo({ top, behavior: 'smooth' }); };
  rail.forEach((b, i) => b.addEventListener('click', () => scrollToChapter(i)));

  // pointer: the camera leans a little toward the cursor
  let mx = 0, my = 0, lx = 0, ly = 0;
  if (matchMedia('(hover: hover)').matches) stage.addEventListener('pointermove', e => { mx = e.clientX / W - .5; my = e.clientY / Hh - .5 });

  const cl = t => Math.min(1, Math.max(0, t)), ease = t => 1 - Math.pow(1 - t, 3);
  const dwell = f => f < .5 ? 4 * f * f * f : 1 - 4 * Math.pow(1 - f, 3);   // linger at each chapter, move quickly between
  const v = new THREE.Vector3(), tv = new THREE.Vector3(), right = new THREE.Vector3(), col = new THREE.Color();
  let p = 0, ps = -1, solid = 1, solidTo = 1, vis = false, running = false, last = 0, t0 = performance.now();
  function frame(now) {
    if (!vis || document.hidden) { running = false; return }
    const dt = Math.min(.1, (now - last) / 1000), t = (now - t0) / 1000; last = now;
    ps = ps < 0 ? p : ps + (p - ps) * Math.min(1, dt * 5);
    const s = ps * N, i = Math.min(N - 1, Math.floor(s)), u = cl((i + dwell(s - i)) / N);
    setChapter(Math.round(cl(p) * N));
    // street closed or opened
    solid += (solidTo - solid) * Math.min(1, dt * 3.2);
    const dark = 1 - solid;
    bg.copy(PALE).lerp(DEEP, dark); scene.fog.color.copy(bg); scene.fog.near = 60 - dark * 30; scene.fog.far = 240 - dark * 40;
    hemi.intensity = 1.25 + solid * .7; grid.material.opacity = .08 + dark * .12;
    dustM.opacity = .28 + dark * .3; dust.position.y = (t * .22) % 3; dust.position.x = Math.sin(t * .07) * 3;
    for (const key in layers) {
      dim[key] += (dimTo[key] - dim[key]) * Math.min(1, dt * 5);
      const shell = key === 'soil' || key === 'surface';
      for (const m of layers[key]) {
        const b = m.userData.base;
        if (m.userData.glow || m.userData.flow) m.opacity = b * dim[key] * dark * grown;
        else if (shell) { m.opacity = m.userData.line ? b * dim[key] * (1 - solid * .65) : (b + (1 - b) * solid) * (solid > .5 ? 1 : dim[key] + (1 - dim[key]) * solid * 2); if (m.userData.c1) m.color.copy(m.userData.c0).lerp(m.userData.c1, solid); const dw = solid > .97 && !!m.userData.c1; if (m.depthWrite !== dw) m.depthWrite = dw; }
        else m.opacity = b * dim[key];
      }
    }
    if (site) {   // machines and trench are solid while they are on show, and only see-through while they fade or stand back
      const on = dim.site > .02, cut = dim.trench > .02; site.g.visible = on || cut; lid.visible = dim.trench < .5;
      for (const o of site.tops) o.visible = o === site.trench ? cut : on;
      for (const key of ['site', 'trench']) { const solidNow = dim[key] > .985; for (const m of layers[key]) { const tr = m.userData.glass || !solidNow; if (m.transparent !== tr) { m.transparent = tr; m.needsUpdate = true; } if (key === 'trench') m.depthWrite = solidNow; } }
      if (on) crew(t, dt, chapter !== N);
    }
    // pipes extend during the cut
    grown = cl((s - .3) / .9);
    for (const g of grow) { const k = ease(cl((s - .3 - g.delay * .18) / .55)); g.m.scale.y = Math.max(.0001, k); g.m.visible = k > .001; }
    for (const f of flows) { for (let n = 0; n < f.n; n++) { const x = ((t * f.speed + n / f.n) % 1) * L - H; f.pos[n * 3] = x; f.pos[n * 3 + 1] = f.fy(x); f.pos[n * 3 + 2] = f.z; } f.g.attributes.position.needsUpdate = true; }
    // camera
    posCurve.getPoint(u, v); tgtCurve.getPoint(u, tv);
    lx += (mx - lx) * Math.min(1, dt * 3); ly += (my - ly) * Math.min(1, dt * 3);
    cam.position.copy(v); cam.lookAt(tv);
    const d = v.distanceTo(tv); right.setFromMatrixColumn(cam.matrixWorld, 0);
    cam.position.addScaledVector(right, lx * d * .07).addScaledVector(UP, -ly * d * .045 + Math.sin(t * .5) * d * .004); cam.lookAt(tv);
    renderer.render(scene, cam);
    for (const l of labels) { v.copy(l.p).project(cam); const ok = v.z < 1 && Math.abs(v.x) < 1.05 && Math.abs(v.y) < 1.05; l.el.style.transform = `translate(${((v.x + 1) / 2 * W).toFixed(1)}px,${((1 - v.y) / 2 * Hh).toFixed(1)}px)`; l.el.classList.toggle('out', !ok); l.el.classList.toggle('flip', v.x > .25); }
    root.style.setProperty('--ft', (1 - cl(ps / .04)).toFixed(3)); root.style.setProperty('--fb', cl((ps - .96) / .04).toFixed(3));
    if (!root.classList.contains('ready')) root.classList.add('ready');
    requestAnimationFrame(frame);
  }
  let grown = 0;
  const play = () => { if (running || !vis) return; running = true; last = performance.now(); requestAnimationFrame(frame) };
  const seen = () => { const r = root.getBoundingClientRect(), span = root.offsetHeight - innerHeight; vis = r.top < innerHeight && r.bottom > 0; p = span > 0 ? cl(-r.top / span) : 0; play() };
  addEventListener('scroll', seen, { passive: true }); addEventListener('resize', seen); seen();
  document.addEventListener('visibilitychange', play);
}
