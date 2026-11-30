// Standalone globe integration. Dependencies are loaded only when a globe is requested.
const THREE_URL = 'https://cdn.jsdelivr.net/npm/three@0.173.0/+esm';
const GLOBE_URL = 'https://cdn.jsdelivr.net/npm/three-globe@2.41.12/+esm';
const CONTROLS_URL = 'https://cdn.jsdelivr.net/npm/three@0.173.0/examples/jsm/controls/OrbitControls.js/+esm';
const TOPO_URL = 'https://cdn.jsdelivr.net/npm/topojson-client@3.1.0/+esm';
const GEO_URL = 'https://cdn.jsdelivr.net/npm/d3-geo@3.1.1/+esm';
const DATA_URL = 'https://cdn.jsdelivr.net/npm/world-atlas@2/countries-110m.json';

export async function createEarth({ container, onSelect = () => {}, onHover = () => {}, reducedMotion = false }) {
  if (!container || typeof container.appendChild !== 'function') throw new TypeError('Earth container must be a DOM element');

  let THREE, ThreeGlobe, OrbitControls, feature, geoContains, geoCentroid;
  try {
    [{ default: ThreeGlobe }, THREE, { OrbitControls }, { feature }, { geoContains, geoCentroid }] = await Promise.all([
      import(GLOBE_URL), import(THREE_URL), import(CONTROLS_URL), import(TOPO_URL), import(GEO_URL),
    ]);
  } catch (cause) {
    throw new Error('Earth rendering dependencies could not be loaded', { cause });
  }

  let world;
  try {
    const response = await fetch(DATA_URL);
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    world = await response.json();
  } catch (cause) {
    throw new Error('Earth country data could not be loaded', { cause });
  }
  let countries;
  try {
    countries = feature(world, world.objects.countries).features;
    if (!countries.length) throw new Error('Empty country collection');
  } catch (cause) {
    throw new Error('Earth country data is invalid', { cause });
  }

  let renderer, globe, controls, observer, raf = 0, focusTween = null, hovered = null;
  let selected = null, pointerStart = null, dragging = false, disposed = false;
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(28, 1, 1, 1500);
  camera.position.set(0, 0, 440);
  const raycaster = new THREE.Raycaster();
  const mouse = new THREE.Vector2();
  const sphere = new THREE.Mesh(new THREE.SphereGeometry(100, 64, 48), new THREE.MeshBasicMaterial());
  // The picking sphere is not added to the scene: it always describes the frontmost Earth surface.
  const direction = new THREE.Vector3();
  const target = new THREE.Vector3();

  function refreshColors() {
    globe.polygonCapColor((d) => d === selected ? 'rgba(191, 134, 104, .24)' : d === hovered ? 'rgba(227, 199, 158, .18)' : 'rgba(0, 0, 0, 0)');
    globe.polygonStrokeColor((d) => d === selected ? '#d6a98a' : d === hovered ? '#d2c4a9' : 'rgba(182, 202, 195, .23)');
  }

  function pick(event) {
    const bounds = renderer.domElement.getBoundingClientRect();
    if (!bounds.width || !bounds.height) return null;
    mouse.set(((event.clientX - bounds.left) / bounds.width) * 2 - 1, 1 - ((event.clientY - bounds.top) / bounds.height) * 2);
    raycaster.setFromCamera(mouse, camera);
    const hit = raycaster.intersectObject(sphere, false)[0];
    if (!hit) return null;
    const { lat, lng } = globe.toGeoCoords(hit.point);
    return countries.find((country) => geoContains(country, [lng, lat])) || null;
  }

  function cancelFocus() { focusTween = null; }
  function onDown(event) {
    cancelFocus();
    pointerStart = { id: event.pointerId, x: event.clientX, y: event.clientY };
    dragging = false;
  }
  function onMove(event) {
    if (pointerStart && event.pointerId === pointerStart.id) {
      if (Math.hypot(event.clientX - pointerStart.x, event.clientY - pointerStart.y) > 5) dragging = true;
      if (dragging) return;
    }
    const found = pick(event);
    if (found !== hovered) {
      hovered = found;
      refreshColors();
      onHover(found);
    }
  }
  function onUp(event) {
    if (!pointerStart || event.pointerId !== pointerStart.id) return;
    const moved = dragging || Math.hypot(event.clientX - pointerStart.x, event.clientY - pointerStart.y) > 5;
    pointerStart = null;
    dragging = false;
    if (moved || !renderer.domElement.contains(event.target)) return;
    const found = pick(event);
    if (found) onSelect(found);
  }
  function onLeave() {
    if (hovered) { hovered = null; refreshColors(); onHover(null); }
  }
  function resize() {
    const width = container.clientWidth, height = container.clientHeight;
    if (!width || !height) return;
    renderer.setSize(width, height);
    camera.aspect = width / height;
    camera.updateProjectionMatrix();
  }
  function tick(now) {
    raf = 0;
    if (disposed || document.hidden) return;
    if (focusTween) {
      const t = Math.min(1, (now - focusTween.start) / 900);
      const eased = t * t * (3 - 2 * t);
      const rotation = new THREE.Quaternion().setFromUnitVectors(focusTween.from, focusTween.to);
      const partialRotation = new THREE.Quaternion().slerp(rotation, eased);
      camera.position.copy(focusTween.from).applyQuaternion(partialRotation).multiplyScalar(focusTween.distance);
      camera.lookAt(0, 0, 0);
      if (t === 1) focusTween = null;
    }
    if (!focusTween) controls.update();
    renderer.render(scene, camera);
    raf = requestAnimationFrame(tick);
  }
  function visibility() {
    if (document.hidden) { cancelAnimationFrame(raf); raf = 0; }
    else if (!raf) raf = requestAnimationFrame(tick);
  }

  try {
    try {
      renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
    } catch (cause) {
      throw new Error('WebGL renderer could not be created', { cause });
    }
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.7));
    renderer.outputColorSpace = THREE.SRGBColorSpace;
    globe = new ThreeGlobe()
      .globeImageUrl('https://unpkg.com/three-globe/example/img/earth-blue-marble.jpg')
      .bumpImageUrl('https://unpkg.com/three-globe/example/img/earth-topology.png')
      .showAtmosphere(true).atmosphereColor('#72969b').atmosphereAltitude(0.12)
      .polygonsData(countries).polygonAltitude(0.002)
      .polygonSideColor(() => 'rgba(0, 0, 0, 0)')
      .polygonsTransitionDuration(reducedMotion ? 0 : 250);
    refreshColors();
    scene.add(globe);
    scene.add(new THREE.AmbientLight(0xc5d9e0, 1.3));
    const sunlight = new THREE.DirectionalLight(0xffe4c5, 2.0);
    sunlight.position.set(200, 120, 300);
    scene.add(sunlight);
    container.appendChild(renderer.domElement);
    controls = new OrbitControls(camera, renderer.domElement);
    controls.enablePan = false;
    controls.enableDamping = !reducedMotion;
    controls.dampingFactor = 0.08;
    controls.rotateSpeed = 0.45;
    controls.enableZoom = true;
    controls.minDistance = 410;
    controls.maxDistance = 650;
    controls.zoomSpeed = 0.7;
    controls.minPolarAngle = 0.12;
    controls.maxPolarAngle = Math.PI - 0.12;
    renderer.domElement.style.touchAction = 'none';
    renderer.domElement.addEventListener('pointerdown', onDown);
    renderer.domElement.addEventListener('pointermove', onMove);
    renderer.domElement.addEventListener('pointerup', onUp);
    renderer.domElement.addEventListener('pointercancel', onLeave);
    renderer.domElement.addEventListener('pointerleave', onLeave);
    renderer.domElement.addEventListener('wheel', cancelFocus, { passive: true });
    observer = new ResizeObserver(resize);
    observer.observe(container);
    document.addEventListener('visibilitychange', visibility);
    resize();
    visibility();
  } catch (error) {
    dispose();
    throw error;
  }

  function focus(feature) {
    if (disposed || !feature) return;
    selected = feature;
    refreshColors();
    const [lng, lat] = geoCentroid(feature);
    if (!Number.isFinite(lng) || !Number.isFinite(lat)) return;
    const point = globe.getCoords(lat, lng, 0);
    target.set(point.x, point.y, point.z).normalize();
    const distance = camera.position.length();
    controls.enableDamping = false;
    controls.update();
    controls.enableDamping = !reducedMotion;
    cancelFocus();
    if (reducedMotion) {
      camera.position.copy(target).multiplyScalar(distance);
      camera.lookAt(0, 0, 0);
      controls.update();
    } else {
      focusTween = { from: camera.position.clone().normalize(), to: target.clone(), distance, start: performance.now() };
    }
  }

  function dispose() {
    if (disposed) return;
    disposed = true;
    cancelAnimationFrame(raf);
    observer?.disconnect();
    document.removeEventListener('visibilitychange', visibility);
    if (renderer) {
      const canvas = renderer.domElement;
      canvas.removeEventListener('pointerdown', onDown);
      canvas.removeEventListener('pointermove', onMove);
      canvas.removeEventListener('pointerup', onUp);
      canvas.removeEventListener('pointercancel', onLeave);
      canvas.removeEventListener('pointerleave', onLeave);
      canvas.removeEventListener('wheel', cancelFocus);
      controls?.dispose();
      canvas.remove();
      renderer.dispose();
      renderer.forceContextLoss();
    }
    if (globe) {
      globe.traverse((object) => {
        object.geometry?.dispose();
        const materials = Array.isArray(object.material) ? object.material : [object.material];
        for (const material of materials) {
          if (!material) continue;
          for (const value of Object.values(material)) if (value?.isTexture) value.dispose();
          material.dispose();
        }
      });
    }
    sphere.geometry.dispose();
    sphere.material.dispose();
  }

  return { countries, focus, dispose };
}
