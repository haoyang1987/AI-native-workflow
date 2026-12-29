export type Point = [number, number, number];
type Plane = { normal: Point; bound: number };
type Face = Point[];

export function box(id: string, center: Point, size: Point, surface: string) {
  return { kind: "box", id, center, size, surface } as const;
}

const boxFaces = [
  [0, 3, 2, 1], [4, 5, 6, 7], [0, 4, 7, 3],
  [1, 2, 6, 5], [0, 1, 5, 4], [3, 7, 6, 2]
];

export function boxCorners({ center: [x, y, z], size: [w, h, d] }): Point[] {
  const l = x - w / 2, r = x + w / 2;
  const b = y - h / 2, t = y + h / 2;
  const n = z - d / 2, s = z + d / 2;
  return [[l, b, n], [r, b, n], [r, t, n], [l, t, n],
    [l, b, s], [r, b, s], [r, t, s], [l, t, s]];
}

export function meshFaces(shape): Face[] {
  const vertices = shape.kind === "box" ? boxCorners(shape) : shape.vertices;
  const faces = shape.kind === "box" ? boxFaces : shape.faces;
  return faces.map(face => face.map(index => vertices[index]));
}

const dot = (a: Point, b: Point) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const sub = (a: Point, b: Point): Point => a.map((x, i) => x - b[i]) as Point;
const cross = (a: Point, b: Point): Point => [
  a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]
];
const EPSILON = 1e-8;
const same = (a: Point, b: Point) => a.every((x, i) => Math.abs(x - b[i]) < EPSILON);
const distinct = (points: Point[]) => points.filter((point, i) =>
  points.findIndex(other => same(point, other)) === i
);

function clipToPlane(faces: Face[], { normal, bound }: Plane): Face[] {
  const result: Face[] = [];
  const cap: Point[] = [];
  for (const face of faces) {
    const next: Face = [];
    for (let i = 0; i < face.length; i++) {
      const a = face[i], b = face[(i + 1) % face.length];
      const da = dot(normal, a) - bound, db = dot(normal, b) - bound;
      const inside = da <= EPSILON;
      if (inside) next.push(a);
      if (inside !== (db <= EPSILON)) {
        const t = da / (da - db);
        const p = a.map((x, j) => x + t * (b[j] - x)) as Point;
        next.push(p);
        cap.push(p);
      }
    }
    const corners = distinct(next);
    if (corners.length >= 3) result.push(corners);
  }
  const ring = distinct(cap);
  if (ring.length >= 3) {
    const center = ring.reduce((a, b) => a.map((n, i) => n + b[i] / ring.length) as Point, [0, 0, 0]);
    let u = cross(Math.abs(normal[0]) > 0.9 ? [0, 1, 0] : [1, 0, 0], normal);
    u = u.map(n => n / Math.hypot(...u)) as Point;
    const v = cross(normal, u);
    const angle = (p: Point) => Math.atan2(dot(sub(p, center), v), dot(sub(p, center), u));
    result.push(ring.sort((a, b) => angle(a) - angle(b)));
  }
  return result;
}

export function hull(id: string, sourceFaces: Face[], surface: string) {
  const vertices = distinct(sourceFaces.flat());
  const faces = sourceFaces.map(face => face.map(point => vertices.findIndex(p => same(p, point))));
  return { kind: "hull", id, vertices, faces, surface } as const;
}

export function prism(id: string, axis: "x" | "z", start: number, end: number,
  profile: [number, number][], surface: string
) {
  const point = ([u, y], along): Point => axis === "z" ? [u, y, along] : [along, y, u];
  // The profile is counterclockwise in its own plane.
  const lower = profile.map(p => point(p, start));
  const upper = profile.map(p => point(p, end));
  const faces = [[...lower].reverse(), upper];
  for (let i = 0; i < lower.length; i++) {
    const j = (i + 1) % lower.length;
    faces.push([lower[i], lower[j], upper[j], upper[i]]);
  }
  return hull(id, axis === "x" ? faces.map(face => face.reverse()) : faces, surface);
}

export function apertureRegions(outline: [number, number][], xMin: number, xMax: number,
  rise: number, inside: boolean
): Plane[][] {
  const breaks = [...new Set([xMin, xMax, ...outline.map(([x]) => x)])].sort((a, b) => a - b);
  const regions: Plane[][] = [];
  for (let i = 1; i < breaks.length; i++) {
    const left = Math.max(breaks[i - 1], xMin), right = Math.min(breaks[i], xMax);
    if (right <= left) continue;
    const mid = (left + right) / 2;
    const lines = outline.flatMap(([ax, aq], j) => {
      const [bx, bq] = outline[(j + 1) % outline.length];
      if (!(Math.min(ax, bx) < mid && mid < Math.max(ax, bx))) return [];
      const slope = (bq - aq) / (bx - ax);
      return [{ slope, intercept: aq - slope * ax }];
    });
    lines.sort((a, b) => (a.slope - b.slope) * mid + a.intercept - b.intercept);
    for (let j = inside ? 1 : 0; j <= lines.length; j += 2) {
      const planes: Plane[] = [{ normal: [-1, 0, 0], bound: -left }, { normal: [1, 0, 0], bound: right }];
      const lo = lines[j - 1], hi = lines[j];
      if (lo) planes.push({ normal: [lo.slope, -1, rise], bound: -lo.intercept });
      if (hi) planes.push({ normal: [-hi.slope, 1, -rise], bound: hi.intercept });
      regions.push(planes);
    }
  }
  return regions;
}

export function cutBox(shape: ReturnType<typeof box>, regions: Plane[][]) {
  return regions.flatMap((planes, i) => {
    const faces = planes.reduce(clipToPlane, meshFaces(shape));
    if (faces.length < 4) return [];
    const volume = faces.reduce((sum, [a, ...rest]) => {
      for (let j = 1; j < rest.length; j++) sum += dot(a, cross(rest[j - 1], rest[j])) / 6;
      return sum;
    }, 0);
    return volume > 1e-10 ? [hull(shape.id + "/" + i, faces, shape.surface)] : [];
  });
}

export function bounds(shapes) {
  const min = [Infinity, Infinity, Infinity], max = [-Infinity, -Infinity, -Infinity];
  for (const shape of shapes) {
    for (const point of shape.kind === "box" ? boxCorners(shape) : shape.vertices) {
      for (let i = 0; i < 3; i++) {
        min[i] = Math.min(min[i], point[i]);
        max[i] = Math.max(max[i], point[i]);
      }
    }
  }
  return { min, max };
}
