import * as THREE from 'three';
import { GLTFLoader } from './vendor/three/GLTFLoader.js';
import { Reflector } from './vendor/three/Reflector.js';
import { MeshoptDecoder } from './vendor/three/meshopt_decoder.module.js';

const MEDIAS = 'assets/visite/';
const WHATSAPP = 'https://wa.me/2250585801856?text=';
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const borne = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const lisse = (t, a, b) => { const x = borne((t - a) / (b - a)); return x * x * (3 - 2 * x); };

const mouvementReduit = matchMedia('(prefers-reduced-motion: reduce)').matches;
const parcours = $('#parcours'), scene2d = $('#scene'), toile = $('#toile'), nav = $('#nav');

/* ---------- Le parcours ----------
   Repère du plan de l'agence : x vers la droite, y vers le fond, en mètres.
   s : position dans le défilement. Deux clés identiques = un arrêt. */
const CLES = [
  // s,  position x,y,  point regardé x,y,z,   réglage portrait {x,y,vx,vy,vz}
  [0.0,  0, -9.8,   0, 0, 2.15,        { y: -10.5, vx: -.35, vz: 1.9 }],
  [0.35, 0, -9.3,   0, 0, 2.15,        { y: -10, vx: -.35, vz: 1.9 }],
  [1.5,  0, -2.6,   0, 8, 1.7],
  [2.1,  .5, .6,   -1.2, 7, 1.6],
  [2.6,  1.3, 1.9, -3.2, 4.75, 1.5,    { vx: -4, vy: 4.4, vz: 1.35 }],
  [3.1,  1.2, 2.3, -3.2, 4.9, 1.5,     { vx: -4, vy: 5.2, vz: 1.35 }],
  [3.7, -1.2, 3.3,  3.4, 4.9, 1.2,     { vx: 3.6, vy: 4.4, vz: 1.2 }],
  [4.4,  0, 7.2,    .2, 14, 1.6],
  [5.0, -1.3, 9.7,  3.4, 12.0, 1.3,   { vx: 3.7, vy: 12.6, vz: 1.35 }],
  [5.5, -1.3, 10.0, 3.4, 12.0, 1.3,   { vx: 3.7, vy: 12.2, vz: 1.35 }],
  [6.1,  1.3, 10.5, -3.2, 11.3, 1.3,   { vx: -3.2, vy: 10.8, vz: 1.3 }],
  [6.8,  0, 14.6,   0, 21, 1.6],
  [7.4,  1.2, 16.4, -3.3, 18.6, 1.0,   { vx: -3.4, vy: 17.6, vz: 1.0 }],
  [7.9,  1.2, 16.8, -3.3, 18.8, 1.0,   { vx: -3.4, vy: 18.4, vz: 1.0 }],
  [8.5, -1.2, 18.4,  3.4, 19.7, 1.2,   { vx: 3.7, vy: 20, vz: 1.2 }],
  [9.1,  .9, 22.6,  -3, 26, 1.4],
  [9.7,  2.4, 25.25, -5, 25.25, 1.15,  { vz: 1.0 }],
  [10.2, 2.4, 25.25, -5, 25.25, 1.15,  { vz: 1.0 }],
  [10.9, .5, 27.0,   0, 33, 1.5],
  [11.6, 0, 28.7,    0, 33.5, 1.35,    { y: 28.0, vz: 1.2 }],
  [12.1, 0, 28.8,    0, 33.5, 1.35,    { y: 28.1, vz: 1.2 }],
];
const FIN = CLES.at(-1)[0];
// fenêtre d'affichage de chaque texte : apparition, plein, plein, disparition
const FENETRES = [[-2, -1, .4, .9], [2.2, 2.6, 3.8, 4.2], [4.65, 5.0, 6.2, 6.6], [7.05, 7.4, 8.6, 9.0], [9.35, 9.7, 10.25, 10.65], [11.1, 11.5, 99, 100]];
const ARRETS = [0, 2.85, 5.25, 7.65, 9.95, 12.1];

/* Interpolation cubique monotone : passe par les clés sans dépasser, et reste
   immobile entre deux clés identiques. */
function courbe(xs, ys) {
  const n = xs.length, d = [], m = [];
  for (let i = 0; i < n - 1; i++) d[i] = (ys[i + 1] - ys[i]) / (xs[i + 1] - xs[i]);
  m[0] = d[0]; m[n - 1] = d[n - 2];
  for (let i = 1; i < n - 1; i++) m[i] = d[i - 1] * d[i] <= 0 ? 0 : 2 * d[i - 1] * d[i] / (d[i - 1] + d[i]);
  return x => {
    x = borne(x, xs[0], xs[n - 1]);
    let i = 0; while (i < n - 2 && x > xs[i + 1]) i++;
    const h = xs[i + 1] - xs[i], t = (x - xs[i]) / h, t2 = t * t, t3 = t2 * t;
    return (2 * t3 - 3 * t2 + 1) * ys[i] + (t3 - 2 * t2 + t) * h * m[i] + (3 * t2 - 2 * t3) * ys[i + 1] + (t3 - t2) * h * m[i + 1];
  };
}
let chemin;
function tracerChemin(portrait) {
  const v = CLES.map(([s, x, y, vx, vy, vz, p]) => {
    const k = { x, y, vx, vy, vz, ...(portrait && p) };
    const dx = k.vx - k.x, dy = k.vy - k.y;
    return { s, x: k.x, y: k.y, cap: Math.atan2(dx, dy), site: Math.atan2(k.vz - 1.6, Math.hypot(dx, dy)) };
  });
  const s = v.map(k => k.s);
  chemin = Object.fromEntries(['x', 'y', 'cap', 'site'].map(c => [c, courbe(s, v.map(k => k[c]))]));
}

/* ---------- Les réalisations exposées ---------- */
const OEUVRES = {
  a1: ['Identité visuelle Forlife Com', 'Notre propre charte, déclinée du mug au véhicule.', 'une identité visuelle'],
  a2: ['Brochure pliée', 'Conception et mise en page d\'un dépliant de menu.', 'une brochure'],
  a3: ['Carnet 2025, Kenam Service', 'Carnet à spirale offert aux clients en fin d\'année.', 'des carnets personnalisés'],
  a5: ['Faire-part façon carte d\'embarquement', 'Invitations de mariage présentées comme des billets d\'avion.', 'des faire-part'],
  a6: ['Affiche « Ma reconnaissance à Dieu »', 'Affiche d\'événement et tee-shirts assortis.', 'une affiche d\'événement'],
  a7: ['Identité visuelle, version noir et or', 'La variante premium de la charte Forlife Com.', 'une identité visuelle'],
  t1: ['Tee-shirt 63 ans d\'indépendance', 'Création pour la fête nationale du 7 août 2023.', 'des tee-shirts'],
  t2: ['Tee-shirt Bonne fête d\'indépendance', 'Création pour la fête nationale du 7 août 2023.', 'des tee-shirts'],
  t3: ['Tee-shirt à message', 'Création typographique pour textile.', 'des tee-shirts'],
  t4: ['Tee-shirt à message', 'Création typographique pour textile.', 'des tee-shirts'],
  t5: ['Tee-shirt à message', 'Création typographique pour textile.', 'des tee-shirts'],
  b1: ['Ensemble d\'anniversaire', 'Tee-shirt et casquette marqués en doré.', 'un tee-shirt d\'anniversaire'],
  b2: ['Maillot « ICI »', 'Marquage au dos en grand format.', 'des maillots'],
  b3: ['Tee-shirt d\'anniversaire', 'Marquage doré sur textile noir.', 'un tee-shirt d\'anniversaire'],
  r1: ['Roll-up Pouyou', 'Farine infantile, Bingerville.', 'un roll-up'],
  r2: ['Roll-up Journées du pagne traditionnel', 'Cinquième édition, août 2024.', 'un roll-up'],
  r3: ['Roll-up Djamana Service CI', 'Négoce et transport international.', 'un roll-up'],
  c1: ['Vitrine Kenam Service', 'Pose de vinyle sur la façade vitrée.', 'un habillage de vitrine'],
  c2: ['Plaque Berekia Immobilier', 'Plaque d\'entrée avec horaires et contacts.', 'une plaque'],
  c3: ['Portes d\'un salon de coiffure', 'Vinyle imprimé sur deux portes vitrées.', 'un habillage de vitrine'],
};

/* ---------- La 3D ---------- */
const K_LUMIERE = 4; // plage des lightmaps, fixée au moment du calcul dans Blender
const MATIERES = {
  brun: '#3A241A', brun2: '#2A1A12', orange: '#E8761F', creme: '#EFE6DA', blanc: '#F4F1EC', noir: '#171412', gris: '#8C8680',
  bois: '#B07A4A', latte: '#9A6238', plafond: '#30201A', plafondc: '#E8DFD3', vert: '#3E5B36', terre: '#A65A35',
  jaune: '#E7B23C', bleu: '#2C5C8A', rouge: '#B8382C', cyc: '#F2F0ED',
  lum: ['#FFE2BC', 9], lumo: ['#FF8A2B', 1.4], enseigne: ['#FFF3E2', 1.6], enseigneo: ['#F2741A', .78], soft: ['#FFF6EA', 14], globe: ['#FFD39A', 16], ecran: ['#FFFFFF', .6],
};
// Courbe « Neutral » de Khronos, ombres un peu relevées : contrairement à AgX, elle garde l'orange de la marque.
THREE.ShaderChunk.tonemapping_pars_fragment = THREE.ShaderChunk.tonemapping_pars_fragment.replace(
  'vec3 CustomToneMapping( vec3 color ) { return color; }',
  `vec3 CustomToneMapping( vec3 color ) {
    const float debut = .76, desat = .15;
    color *= toneMappingExposure;
    color = pow( mix( vec3( dot( color, vec3( .2126, .7152, .0722 ) ) ), color, .93 ), vec3( .88 ) );
    float pic = max( color.r, max( color.g, color.b ) );
    if ( pic < debut ) return color;
    float d = 1. - debut, pic2 = 1. - d * d / ( pic + d - debut );
    color *= pic2 / pic;
    return mix( color, vec3( pic2 ), 1. - 1. / ( desat * ( pic - pic2 ) + 1. ) );
  }`);
let rendu, scene, camera, sol, portes = [], cliquables = [], pret = false, aRedessiner = true;

async function ouvrirAgence() {
  rendu = new THREE.WebGLRenderer({ canvas: toile, antialias: true, powerPreference: 'high-performance' });
  rendu.toneMapping = THREE.CustomToneMapping;
  rendu.toneMappingExposure = 1.3;
  scene = new THREE.Scene();
  camera = new THREE.PerspectiveCamera(58, 1, .08, 90);
  camera.rotation.order = 'YXZ';

  const petit = Math.min(screen.width, screen.height) < 700;
  let fait = 0; const total = 5 + 22;
  const avance = v => { fait++; $('#chargement i').style.transform = `scaleX(${borne(fait / total, .03)})`; return v; };
  const images = new THREE.TextureLoader();
  const texture = async (nom, reglages = {}) => {
    const t = await images.loadAsync(MEDIAS + nom);
    t.colorSpace = THREE.SRGBColorSpace; t.flipY = false; t.anisotropy = Math.min(8, rendu.capabilities.getMaxAnisotropy());
    return avance(Object.assign(t, reglages));
  };
  const gltf = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);
  const zones = ['ext', 'a', 'b'];
  const taille = petit ? '-s' : '';
  const [bois, lumiereSol, ...charges] = await Promise.all([
    texture('bois.webp', { wrapS: THREE.RepeatWrapping, wrapT: THREE.RepeatWrapping }),
    texture('lumiere-sol.webp'),
    ...zones.map(z => Promise.all([gltf.loadAsync(`${MEDIAS}agence-${z}.glb`), texture(`lumiere-${z}${taille}.webp`, { channel: 1 })])),
  ]);
  const boisDebout = bois.clone(); boisDebout.rotation = Math.PI / 2; boisDebout.needsUpdate = true;

  const visuels = [];
  for (const [modele, lumiere] of charges) {
    const cache = {};
    const matiere = nom => {
      if (cache[nom]) return cache[nom];
      const def = MATIERES[nom], eclaire = Array.isArray(def);
      const m = new THREE.MeshBasicMaterial({ color: eclaire ? def[0] : def, side: nom === 'vert' ? THREE.DoubleSide : THREE.FrontSide });
      // vues par la tranche, les lattes du comptoir perçaient le logo posé devant elles
      if (nom === 'latte') { m.polygonOffset = true; m.polygonOffsetFactor = 4; m.polygonOffsetUnits = 40; }
      if (eclaire) m.color.multiplyScalar(def[1]);
      else { m.lightMap = lumiere; m.lightMapIntensity = K_LUMIERE * Math.PI; }
      if (nom === 'bois') m.map = bois;
      if (nom === 'latte' || nom === 'brun') m.map = boisDebout;
      return cache[nom] = m;
    };
    modele.scene.traverse(o => {
      if (!o.isMesh) return;
      const id = o.material.name.startsWith('m_') && o.material.name.slice(2).replace(/[._]\d+$/, ''); // Blender suffixe les doublons
      if (id) {
        // légèrement surexposés pour que les couleurs des clients restent franches
        const m = new THREE.MeshBasicMaterial({ lightMap: lumiere, lightMapIntensity: K_LUMIERE * Math.PI * 1.25, transparent: id[0] === 't', alphaTest: id[0] === 't' ? .4 : 0, side: THREE.DoubleSide });
        if (id === 'reel' || id === 'a7') { m.lightMap = null; m.color.setScalar(.75); }
        o.material = m;
        visuels.push(texture(`oeuvres/${id}.webp`).then(t => { m.map = t; m.needsUpdate = true; aRedessiner = true; }));
        if (OEUVRES[id]) { o.userData.id = id; cliquables.push(o); }
      } else o.material = matiere(o.material.name);
    });
    scene.add(modele.scene);
  }
  poserSol(lumiereSol, petit);
  poserCiel(); poserVitrages(); poserHalos();
  await Promise.all(visuels);

  dimensionner();
  rendu.compile(scene, camera);
  pret = true; document.documentElement.classList.add('pret');
}

/* Sol réfléchissant : terrazzo ciré dedans, pavés mouillés dehors. */
function poserSol(lumiere, petit) {
  const cote = 128, grains = new Uint8Array(cote * cote * 4);
  for (let i = 0; i < grains.length; i++) grains[i] = Math.random() * 256;
  const bruit = new THREE.DataTexture(grains, cote, cote);
  bruit.wrapS = bruit.wrapT = THREE.RepeatWrapping; bruit.magFilter = THREE.LinearFilter; bruit.minFilter = THREE.LinearMipmapLinearFilter; bruit.generateMipmaps = true; bruit.needsUpdate = true;
  sol = new Reflector(new THREE.PlaneGeometry(26, 48), {
    textureWidth: petit ? 384 : 1024, textureHeight: petit ? 512 : 768, multisample: 0, clipBias: .002,
    shader: {
      name: 'Sol', uniforms: { color: { value: null }, tDiffuse: { value: null }, textureMatrix: { value: null }, lumiere: { value: null }, bruit: { value: null } },
      vertexShader: `uniform mat4 textureMatrix; varying vec4 vR; varying vec3 vP; varying vec2 vU;
        void main(){ vU=uv; vR=textureMatrix*vec4(position,1.); vP=(modelMatrix*vec4(position,1.)).xyz; gl_Position=projectionMatrix*viewMatrix*vec4(vP,1.); }`,
      fragmentShader: `uniform sampler2D tDiffuse,lumiere,bruit; varying vec4 vR; varying vec3 vP; varying vec2 vU;
        #include <common>
        void main(){
          float dehors=step(.02,vP.z);
          vec3 l=texture2D(lumiere,vec2(vU.x,1.-vU.y)).rgb; l*=${K_LUMIERE.toFixed(1)};
          vec4 fin=texture2D(bruit,vP.xz*.42), gros=texture2D(bruit,vP.xz*.021);
          float eclat=smoothstep(.74,.86,fin.r);
          vec3 dedans=mix(vec3(.235,.195,.16),vec3(.36,.31,.26),eclat)*(.93+.14*gros.g);
          vec2 pave=vec2(vP.x+.45*mod(floor(vP.z/.6),2.),vP.z)/vec2(.9,.6), q=abs(fract(pave)-.5);
          float joint=smoothstep(.485,.5,max(q.x,q.y));
          vec3 rue=vec3(.115,.105,.11)*(.8+.4*fin.g)*(1.-.45*joint);
          vec3 v=cameraPosition-vP; float d=length(v), c=v.y/d;
          float fres=pow(1.-c,4.);
          float flaque=smoothstep(.3,.75,gros.r*.6+texture2D(bruit,vP.zx*.013).g*.4);
          float r=mix(.05+.42*fres, mix(.05,.16,flaque)+mix(.28,.62,flaque)*fres, dehors);
          vec2 u=vR.xy/vR.w+(fin.ba-.5)*.0015; float flou=mix(3.2,1.2,flaque*dehors); vec2 e=vec2(.004,.011)*flou/3.2;
          vec3 m=(texture2D(tDiffuse,u,flou).rgb*2.+texture2D(tDiffuse,u+e*vec2(.8,1.),flou).rgb+texture2D(tDiffuse,u+e*vec2(-.8,-1.),flou).rgb+texture2D(tDiffuse,u+e*vec2(-.5,2.),flou).rgb+texture2D(tDiffuse,u+e*vec2(.5,-2.),flou).rgb)/6.;
          gl_FragColor=vec4(mix(dedans,rue,dehors)*l+min(m,vec3(2.2))*r,1.);
          #include <tonemapping_fragment>
          #include <colorspace_fragment>
        }`,
    },
  });
  // les mipmaps du reflet servent de flou, bien moins cher qu'un flou à plusieurs passes
  const reflet = sol.getRenderTarget().texture; reflet.generateMipmaps = true; reflet.minFilter = THREE.LinearMipmapLinearFilter;
  sol.material.uniforms.lumiere.value = lumiere; sol.material.uniforms.bruit.value = bruit;
  sol.rotation.x = -Math.PI / 2; sol.position.set(0, 0, -10);
  scene.add(sol);
}

function dessiner(l, h, trait) {
  const c = document.createElement('canvas'); c.width = l; c.height = h; trait(c.getContext('2d'));
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
}

function poserCiel() {
  const t = dessiner(4, 256, g => {
    const d = g.createLinearGradient(0, 0, 0, 256);
    [[0, '#16204a'], [.3, '#2f3a6e'], [.41, '#77608a'], [.47, '#d98a62'], [.52, '#f0a45e']].forEach(([p, c]) => d.addColorStop(p, c));
    g.fillStyle = d; g.fillRect(0, 0, 4, 256);
  });
  scene.add(new THREE.Mesh(new THREE.SphereGeometry(70, 24, 24), new THREE.MeshBasicMaterial({ map: t, side: THREE.BackSide })));
}

function poserVitrages() {
  const verre = new THREE.MeshBasicMaterial({ color: '#cfdcf5', transparent: true, opacity: .07, depthWrite: false, side: THREE.DoubleSide });
  const noir = new THREE.MeshBasicMaterial({ color: '#0d0a09' }), laiton = new THREE.MeshBasicMaterial({ color: '#e8761f' });
  const panneau = (l, h, x, y, z, parent = scene, m = verre) => { const p = new THREE.Mesh(new THREE.PlaneGeometry(l, h), m); p.position.set(x, y, z); parent.add(p); return p; };
  panneau(1.9, 2.36, -2.33, 1.2, .02); panneau(1.9, 2.36, 2.33, 1.2, .02); panneau(6.5, .4, 0, 2.66, .02);
  const vinyle = dessiner(512, 512, g => {
    g.fillStyle = '#fff'; g.textAlign = 'center';
    g.font = '600 66px Poppins'; g.fillText('Ouvert', 256, 150);
    g.font = '500 36px Poppins'; ['Lundi à vendredi', '8 h à 18 h', 'Samedi', '8 h à 14 h'].forEach((t, i) => g.fillText(t, 256, 230 + i * 50 + (i > 1 ? 22 : 0)));
  });
  for (const cote of [-1, 1]) {
    const gond = new THREE.Group(); gond.position.set(cote * 1.3, 0, .02);
    panneau(1.26, 2.36, -cote * .64, 1.2, 0, gond);
    const barre = (l, h, x, y, m = noir, p = .05) => { const b = new THREE.Mesh(new THREE.BoxGeometry(l, h, p), m); b.position.set(x, y, 0); gond.add(b); };
    barre(.05, 2.38, -cote * .03, 1.2); barre(.05, 2.38, -cote * 1.26, 1.2); barre(1.26, .05, -cote * .64, 2.36); barre(1.26, .09, -cote * .64, .06);
    barre(.035, .8, -cote * 1.17, 1.15, laiton, .14);
    if (cote > 0) panneau(.7, .7, -.62, 1.5, .01, gond, new THREE.MeshBasicMaterial({ map: vinyle, transparent: true, depthWrite: false }));
    scene.add(gond); portes.push([gond, cote]);
  }
}

/* Halo autour des sources lumineuses, à la place d'un post-traitement trop lourd sur téléphone. */
function poserHalos() {
  const t = dessiner(128, 128, g => {
    const d = g.createRadialGradient(64, 64, 0, 64, 64, 64);
    [[0, .55], [.25, .24], [.55, .07], [1, 0]].forEach(([p, a]) => d.addColorStop(p, `rgba(255,255,255,${a})`));
    g.fillStyle = d; g.fillRect(0, 0, 128, 128);
  });
  const halo = (x, y, h, l, ht, couleur, force) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(l, ht), new THREE.MeshBasicMaterial({ map: t, color: couleur, opacity: force, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }));
    m.position.set(x, h, -y); scene.add(m);
  };
  halo(-2.35, -.3, 4.3, 2.9, 2.9, '#ff7a1c', .5); halo(.4, -.3, 4.3, 5, 2.2, '#ffc48a', .4);
  halo(0, 33.6, 2.5, 2.6, 2.4, '#ff7a1c', .3); halo(1.4, 31.9, 1.43, 1.3, 1.3, '#ffb366', .8);
}

/* ---------- Défilement ---------- */
let s = 0, cible = 0, avant = 0, etapeActive = -1, enVue = true;
function dimensionner() {
  const l = scene2d.clientWidth, h = scene2d.clientHeight, portrait = l / h < .8;
  tracerChemin(portrait);
  if (rendu) {
    rendu.setPixelRatio(Math.min(devicePixelRatio, l < 820 ? 1.75 : 2));
    rendu.setSize(l, h, false);
    camera.aspect = l / h; camera.fov = portrait ? 74 : l / h < 1.3 ? 66 : 58; // on remonte le décor : le bas de l'écran est réservé au texte
    camera.setViewOffset(l, h, 0, h * (portrait ? .1 : .07), l, h);
  }
  aRedessiner = true; lireDefilement();
}
function lireDefilement() {
  const course = parcours.offsetHeight - innerHeight;
  cible = borne(scrollY / course) * FIN;
  enVue = scrollY < parcours.offsetHeight;
  nav.classList.toggle('clair', scrollY > parcours.offsetHeight - 70);
}
function habiller() {
  $$('.etape').forEach((e, i) => {
    const [a, b, c, d] = FENETRES[i], o = lisse(s, a, b) * (1 - lisse(s, c, d));
    e.style.opacity = o; e.style.visibility = o < .01 ? 'hidden' : 'visible';
    e.style.transform = mouvementReduit ? '' : `translateY(${(1 - lisse(s, a, b)) * 26 - lisse(s, c, d) * 18}px)`;
    e.classList.toggle('active', o > .6);
  });
  // l'enseigne de la façade porte déjà le nom : la marque du menu attend qu'on soit entré
  nav.style.setProperty('--marque', lisse(s, 1.1, 1.8));
  const ici = ARRETS.reduce((m, a, i) => s > a - .75 ? i : m, 0);
  if (ici !== etapeActive) {
    etapeActive = ici;
    $$('.plan button').forEach((b, i) => { b.classList.toggle('ici', i === ici); i === ici ? b.setAttribute('aria-current', 'step') : b.removeAttribute('aria-current'); });
  }
  $('#astuce').classList.toggle('visible', pret && !astuceVue && s > 2.5 && s < 4);
}
function image(temps) {
  requestAnimationFrame(image);
  const dt = Math.min(.05, (temps - avant) / 1000); avant = temps;
  if (!enVue && !aRedessiner) return;
  const ecart = cible - s;
  if (Math.abs(ecart) > .0004) { s = mouvementReduit ? cible : s + ecart * (1 - Math.exp(-dt * 6)); aRedessiner = true; }
  if (!aRedessiner) return;
  aRedessiner = false;
  habiller();
  if (!pret) return;
  camera.position.set(chemin.x(s), 1.6, -chemin.y(s));
  camera.rotation.set(chemin.site(s), -chemin.cap(s), 0);
  const ouverture = lisse(s, .7, 1.35) * 1.45;
  portes.forEach(([g, cote]) => { g.rotation.y = -cote * ouverture; });
  rendu.render(scene, camera);
}
function aller(i) {
  const course = parcours.offsetHeight - innerHeight;
  scrollTo({ top: ARRETS[i] / FIN * course, behavior: mouvementReduit ? 'auto' : 'smooth' });
}

/* ---------- Réalisations : ouvrir une fiche ---------- */
const rayon = new THREE.Raycaster(), pointeur = new THREE.Vector2(), fiche = $('#fiche');
let astuceVue = false;
function viser(e) {
  if (!pret) return null;
  const r = toile.getBoundingClientRect();
  pointeur.set((e.clientX - r.left) / r.width * 2 - 1, 1 - (e.clientY - r.top) / r.height * 2);
  rayon.setFromCamera(pointeur, camera); rayon.far = 9;
  // on teste toute la scène : un cadre caché par un mur ne doit pas répondre
  const touche = rayon.intersectObjects(scene.children, true).find(t => t.object !== sol && !t.object.material.transparent || t.object.userData.id);
  return touche?.object.userData.id ?? null;
}
toile.addEventListener('pointermove', e => { if (e.pointerType === 'mouse') toile.classList.toggle('survol', !!viser(e)); });
toile.addEventListener('click', e => {
  const id = viser(e); if (!id) return;
  const [titre, texte, demande] = OEUVRES[id];
  astuceVue = true;
  $('#fiche-image').src = `${MEDIAS}oeuvres/${id}.webp`; $('#fiche-image').alt = titre;
  $('#fiche-titre').textContent = titre; $('#fiche-texte').textContent = texte;
  $('#fiche-lien').href = WHATSAPP + encodeURIComponent(`Bonjour Forlife Com, j'ai vu « ${titre} » pendant la visite de votre agence. Je voudrais un devis pour ${demande}.`);
  fiche.showModal(); aRedessiner = true;
});
$('#fiche-fermer').addEventListener('click', () => fiche.close());
fiche.addEventListener('click', e => { if (e.target === fiche) fiche.close(); });

/* ---------- Demande de devis ---------- */
const formulaire = $('#formulaire');
function rediger() {
  const f = new FormData(formulaire), champ = n => (f.get(n) || '').trim(), besoins = f.getAll('besoin');
  const liste = besoins.length > 1 ? `${besoins.slice(0, -1).join(', ')} et ${besoins.at(-1)}` : besoins[0];
  return [
    `Bonjour Forlife Com${champ('nom') ? `, ici ${champ('nom')}` : ''}.`,
    liste ? `Je voudrais un devis pour ${liste}.` : 'Je voudrais un devis.',
    champ('delai') && `Pour quand : ${champ('delai')}.`,
    champ('details'),
  ].filter(Boolean).join('\n');
}
const montrer = () => { $('#apercu').textContent = rediger(); };
formulaire.addEventListener('input', montrer);
formulaire.addEventListener('submit', e => { e.preventDefault(); open(WHATSAPP + encodeURIComponent(rediger()), '_blank', 'noopener'); });
$$('[data-wa]').forEach(a => { a.href = WHATSAPP + encodeURIComponent('Bonjour Forlife Com, je viens de visiter votre agence en ligne et je voudrais un devis.'); });
$$('[data-vers]').forEach(b => b.addEventListener('click', () => aller(+b.dataset.vers)));

montrer(); dimensionner();
addEventListener('scroll', lireDefilement, { passive: true });
new ResizeObserver(dimensionner).observe(scene2d);
requestAnimationFrame(image);
document.fonts.load('600 66px Poppins').then(ouvrirAgence).then(() => { aRedessiner = true; }).catch(erreur => {
  // sans WebGL la page garde l'image d'entrée, les textes et les contacts
  console.error('Visite 3D indisponible', erreur); $('#chargement').hidden = true; parcours.style.height = '500vh'; lireDefilement();
});
