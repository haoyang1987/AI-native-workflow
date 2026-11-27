const BUILD_SHA = "ded2789397016ea171a2c757787f418bddd7f2ade861da715b8dadc9da249b4b";
const CACHE_NAME = `echo-merge-s3-${BUILD_SHA}`;
const CORE = [
  "./",
  "./app.mjs",
  "./build.sha256",
  "./content/bank.v2.json",
  "./content/readings.s3.json",
  "./content/scenes/interview_v3.json",
  "./content/scenes/meeting_v3.json",
  "./content/scenes/scene_interview_v3.jpg",
  "./content/scenes/scene_meeting_v3.svg",
  "./content/scenes/scene_study_v3.svg",
  "./content/scenes/study_v3.json",
  "./core/bank.mjs",
  "./core/migrate.mjs",
  "./core/queue.mjs",
  "./core/scheduler.mjs",
  "./core/storage.mjs",
  "./icon.svg",
  "./index.html",
  "./manifest.webmanifest",
  "./styles.css",
  "./vendor/LICENSE",
  "./vendor/ts-fsrs-5.3.1.mjs",
  "./views/render.mjs",
  "./sw.js"
];

self.addEventListener('install', (event) => {
  event.waitUntil(caches.open(CACHE_NAME).then((cache) => cache.addAll(CORE)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', (event) => {
  event.waitUntil(caches.keys().then((keys) => Promise.all(keys.filter((key) => key !== CACHE_NAME).map((key) => caches.delete(key))).then(() => self.clients.claim())));
});

self.addEventListener('fetch', (event) => {
  if (event.request.method !== 'GET') return;
  event.respondWith(caches.match(event.request).then((cached) => {
    if (cached) return cached;
    return fetch(event.request).then((response) => {
      const copy = response.clone();
      caches.open(CACHE_NAME).then((cache) => cache.put(event.request, copy));
      return response;
    }).catch(() => event.request.mode === 'navigate' ? caches.match('./index.html') : Response.error());
  }));
});
