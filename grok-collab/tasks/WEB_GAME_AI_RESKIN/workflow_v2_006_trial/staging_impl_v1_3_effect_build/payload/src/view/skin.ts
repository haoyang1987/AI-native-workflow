export const SKIN = {
  primary: {
    name: "K2 裂巷救援",
    actors: {
      hero: { model: "SKL-0052", url: "/assets/k2/hero.glb",
        sha256: "997a6027266ba1fc5ec71d61007cc9e08473a3a4535d264e8fded1927561472f" },
      skeleton: { model: "rattle-bones", bone: "#e6dfc5", dark: "#332e32", tint: "#c4b291" },
      refugee: { model: "CHR-0074", url: "/assets/k2/survivor.glb",
        sha256: "99d852d24a8520440306b5563520cf43a55f7067d7d26548ee0a460a3d6a09f6" }
    },
    surfaces: {
      "plinth": "#636568", "plinth-light": "#a49483", "gate-red": "#7e3c2d",
      "gate-gold": "#bf9465", "black-wood": "#362a26", "hero-roof": "#355a58", "roof-rim": "#233f41",
      "timber": "#6a4935", "timber-edge": "#967854", "table-top": "#977650",
      "wood-roof": "#917254", "tile-roof": "#786555", "rack": "#685640",
      "stored-brick": "#b49b7f", "mortar": "#51483c", "iron-tie": "#4b4440",
      "break-stone": "#b49b7f", "boundary-stone": "#928477",
      "break-cap": "#c2ab8c", "boundary-cap": "#a69b89"
    },
    floor: ["#aa9e86", "#b1a187", "#b8a990", "#a99a83", "#b5a792"],
    sky: "#d9c8aa", ambient: "#f2e3d0", sunlight: "#fff0d4", metal: "#48515a",
    brickPad: "#3b847f", coinPad: "#9d7229", pattern: "#ffdfa3", camp: "#a5b8a2"
  },
  alternate: {
    name: "暮雪砖巷",
    actors: {
      hero: { model: "caravan-guard", cloth: "#3a507d", trim: "#d9bd84", leather: "#473d62", skin: "#bd836b", hair: "#3c3444" },
      skeleton: { model: "rattle-bones", bone: "#f5e8d0", dark: "#3b3547", tint: "#aaa4b0" },
      refugee: { model: "silk-worker", cloth: "#b84f54", trim: "#e6af8c", skin: "#e7aa8b", hair: "#563440" }
    },
    surfaces: {
      "plinth": "#656d7c", "plinth-light": "#b2b3ba", "gate-red": "#723a54",
      "gate-gold": "#d4b385", "black-wood": "#363343", "hero-roof": "#57568a", "roof-rim": "#3b5274",
      "timber": "#625364", "timber-edge": "#786077", "table-top": "#8e6c70",
      "wood-roof": "#81768e", "tile-roof": "#657895", "rack": "#777584",
      "stored-brick": "#9d96a7", "mortar": "#676477", "iron-tie": "#464550",
      "break-stone": "#ac9fae", "boundary-stone": "#9599a7",
      "break-cap": "#c3b8bf", "boundary-cap": "#b4b7c7"
    },
    floor: ["#a7a6b3", "#aaa9bc", "#b8b7c4", "#b6b9c4", "#a0a7b2"],
    sky: "#cad0e1", ambient: "#e0e7ff", sunlight: "#ffe1ca", metal: "#55607a",
    brickPad: "#57768b", coinPad: "#77626e", pattern: "#ffedcf", camp: "#a2a8c4"
  }
};
