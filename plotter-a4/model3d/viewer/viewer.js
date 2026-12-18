// Pregledač 3D modela plotera: three.js, preseci ravnima po X/Y/Z, slojevi, izbor dela klikom.
// Model je u mm sa Z nagore; scena ga okreće tako da Z modela bude Y sveta (svet: x, z, -y).
import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";

const GY = 215, CX = 230;
const OPSEG = { x: [-70, 530], y: [0, 400], z: [-18, 140] };
const el = (id) => document.getElementById(id);
const scenaEl = el("scena");

const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.localClippingEnabled = true;
scenaEl.prepend(renderer.domElement);

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(32, 1, 5, 6000);
const controls = new OrbitControls(camera, renderer.domElement);
controls.enableDamping = true;
controls.dampingFactor = 0.12;
controls.addEventListener("change", () => (prljavo = true));
let prljavo = true;

scene.add(new THREE.HemisphereLight(0xffffff, 0x8a8f96, 1.5));
const sunce = new THREE.DirectionalLight(0xffffff, 1.9);
sunce.position.set(300, 700, 500);
scene.add(sunce);
const kontra = new THREE.DirectionalLight(0xffffff, 0.6);
kontra.position.set(-400, 300, -500);
scene.add(kontra);

const model = new THREE.Group();
model.rotation.x = -Math.PI / 2;          // Z modela -> Y sveta
scene.add(model);

const ravan = new THREE.Plane(new THREE.Vector3(0, -1, 0), 1e6);
const stanje = { osa: "", polozaj: 215, okrenuto: false };
const slojevi = {};                        // grupa -> [Object3D]
const mete = [];                           // mreže za izbor klikom

function b64(tekst, Tip) {
  const bin = atob(tekst);
  const buf = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) buf[i] = bin.charCodeAt(i);
  return new Tip(buf.buffer);
}

function dodajDeo(d) {
  const geo = new THREE.BufferGeometry();
  geo.setAttribute("position", new THREE.BufferAttribute(b64(d.pos, Float32Array), 3));
  geo.setIndex(new THREE.BufferAttribute(b64(d.idx, Uint32Array), 1));
  const ravno = geo.toNonIndexed();
  ravno.computeVertexNormals();
  const boja = new THREE.Color(d.boja);
  const spolja = new THREE.Mesh(ravno, new THREE.MeshStandardMaterial({
    color: boja, roughness: 0.62, metalness: 0.08, clippingPlanes: [ravan],
    polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1 }));
  // Zadnje strane u ravnoj boji: na preseku izgledaju kao popunjena presečena površina.
  const presek = new THREE.Mesh(ravno, new THREE.MeshBasicMaterial({
    color: boja.clone().multiplyScalar(0.62), side: THREE.BackSide, clippingPlanes: [ravan] }));
  const ivice = new THREE.LineSegments(new THREE.EdgesGeometry(ravno, 28), new THREE.LineBasicMaterial({
    color: 0x10161b, transparent: true, opacity: 0.55, clippingPlanes: [ravan] }));
  const g = new THREE.Group();
  g.add(spolja, presek, ivice);
  spolja.userData.naziv = d.naziv;
  model.add(g);
  (slojevi[d.grupa] ||= []).push(g);
  mete.push(spolja);
}

function postaviRavan() {
  const { osa, polozaj, okrenuto } = stanje;
  const s = okrenuto ? -1 : 1;
  if (!osa) ravan.set(new THREE.Vector3(0, -1, 0), 1e6);
  // Podrazumevano ostaje: x <= položaj, y >= položaj (pogled spreda u presek), z <= položaj.
  else if (osa === "x") ravan.set(new THREE.Vector3(-s, 0, 0), s * polozaj);
  else if (osa === "y") ravan.set(new THREE.Vector3(0, 0, -s), -s * polozaj);
  else ravan.set(new THREE.Vector3(0, -s, 0), s * polozaj);
  const klizac = el("polozaj");
  klizac.disabled = !osa;
  if (osa) {
    [klizac.min, klizac.max] = OPSEG[osa];
    klizac.value = polozaj;
  }
  el("osa-ime").textContent = osa ? `ravan ${osa.toUpperCase()} =` : "presek isključen";
  el("polozaj-v").textContent = osa ? `${polozaj.toFixed(1)} mm` : "";
  for (const b of el("ose").querySelectorAll("[data-o]")) b.setAttribute("aria-pressed", String(b.dataset.o === osa));
  el("okreni").setAttribute("aria-pressed", String(okrenuto));
  prljavo = true;
}

// Kamera: smer gledanja i cilj zadati u koordinatama modela (x, y, z).
const uSvet = (x, y, z) => new THREE.Vector3(x, z, -y);
function pogled(odakle, cilj, daljina) {
  const c = uSvet(...cilj);
  controls.target.copy(c);
  camera.position.copy(c).add(uSvet(...odakle).normalize().multiplyScalar(daljina));
  camera.up.set(0, 1, 0);
  if (Math.abs(odakle[0]) + Math.abs(odakle[1]) < 1e-6) camera.up.set(0, 0, -1);   // pogled odozgo: +Y modela nagore
  controls.update();
  prljavo = true;
}
const POGLEDI = {
  izo: () => pogled([-0.75, -1, 0.72], [230, 200, 30], 1350),
  spreda: () => pogled([0, -1, 0.12], [230, 200, 45], 1250),
  odozgo: () => pogled([0, 0, 1], [230, 200, 0], 1350),
  sdesna: () => pogled([1, -0.02, 0.12], [230, 200, 45], 1150),
};
const PRESECI = {
  most: () => { presek("y", GY, false); pogled([-0.18, -1, 0.2], [230, GY, 50], 880); },
  olovka: () => { presek("x", CX, false); pogled([1, -0.45, 0.2], [CX, GY - 40, 62], 420); },
  motory: () => { presek("y", 379, false); pogled([-0.35, -1, 0.3], [-10, 379, 22], 330); },
  zatezac: () => { presek("y", 15, false); pogled([-0.35, -1, 0.3], [-10, 15, 20], 300); },
  motorx: () => { presek("y", GY, false); pogled([0.3, -1, 0.2], [440, GY, 70], 420); },
  vodoravno: () => { presek("z", 24, false); pogled([-0.2, -0.55, 1], [230, 200, 0], 1250); },
};
function presek(osa, polozaj, okrenuto) {
  Object.assign(stanje, { osa, polozaj, okrenuto });
  postaviRavan();
}

// ---- kontrole
el("pogledi").addEventListener("click", (e) => POGLEDI[e.target.dataset.p]?.());
el("preseci").addEventListener("click", (e) => PRESECI[e.target.dataset.s]?.());
el("ose").addEventListener("click", (e) => {
  const o = e.target.dataset.o;
  if (o === undefined) return;
  const [a, b] = OPSEG[o] || [0, 0];
  presek(o, o === "x" ? CX : o === "y" ? GY : o === "z" ? 24 : (a + b) / 2, stanje.okrenuto);
});
el("okreni").addEventListener("click", () => presek(stanje.osa, stanje.polozaj, !stanje.okrenuto));
el("polozaj").addEventListener("input", (e) => presek(stanje.osa, Number(e.target.value), stanje.okrenuto));

// ---- izbor dela klikom (deo isečen presekom se preskače)
const zrak = new THREE.Raycaster();
let dole = null;
renderer.domElement.addEventListener("pointerdown", (e) => (dole = [e.clientX, e.clientY]));
renderer.domElement.addEventListener("pointerup", (e) => {
  if (!dole || Math.hypot(e.clientX - dole[0], e.clientY - dole[1]) > 4) return;
  const r = renderer.domElement.getBoundingClientRect();
  zrak.setFromCamera(new THREE.Vector2(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1), camera);
  const pogodak = zrak.intersectObjects(mete.filter((m) => m.parent.visible), false)
    .find((p) => ravan.distanceToPoint(p.point) >= 0);
  el("izabrano").textContent = pogodak ? pogodak.object.userData.naziv : "";
});

function velicina() {
  const w = scenaEl.clientWidth, h = scenaEl.clientHeight;
  renderer.setSize(w, h, false);
  camera.aspect = w / Math.max(h, 1);
  camera.updateProjectionMatrix();
  prljavo = true;
}
new ResizeObserver(velicina).observe(scenaEl);

function crtaj() {
  requestAnimationFrame(crtaj);
  if (controls.update() || prljavo) {
    prljavo = false;
    renderer.render(scene, camera);
  }
}

async function start() {
  try {
    const [delovi, grupe] = await Promise.all([
      fetch("model.json").then((r) => r.json()), fetch("grupe.json").then((r) => r.json())]);
    delovi.forEach(dodajDeo);
    const kutija = el("slojevi");
    for (const g of grupe) {
      if (!slojevi[g.id]) continue;
      const l = document.createElement("label");
      l.className = "sloj";
      l.innerHTML = `<input type="checkbox" id="sloj-${g.id}" checked><span class="boja" style="background:${g.boja}"></span><span></span>`;
      l.lastChild.textContent = g.naziv;
      l.firstChild.addEventListener("change", (e) => {
        slojevi[g.id].forEach((o) => (o.visible = e.target.checked));
        prljavo = true;
      });
      kutija.append(l);
    }
    el("status").textContent = `${delovi.length} delova · koordinate: X udesno, Y unazad, Z nagore; (0,0,0) = prednji levi ugao rama`;
  } catch (g) {
    el("status").textContent = "Model nije učitan (model.json nije dostupan). Osveži stranicu.";
    console.error(g);
  }
  velicina();
  postaviRavan();
  POGLEDI.izo();
  window.ploter = { PRESECI, POGLEDI, slojevi, spremno: true };
  crtaj();
}
start();
