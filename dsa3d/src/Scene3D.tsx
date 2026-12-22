import React from "react";
import * as THREE from "three";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import { Cell, Color, Viz } from "./types";
import { CANVAS_H, WIDTH } from "./theme";

const PITCH = 1.18;
const FILL: Record<Color | "base", string> = {
  base: "#3d4470",
  blue: "#3b82f6",
  coral: "#e8704a",
  green: "#22c55e",
  dim: "#232333",
};
const ease = (t: number) => 1 - Math.pow(1 - Math.min(1, Math.max(0, t)), 3);

// Textures are drawn once per (text, color) on a 2D canvas, so no font file or network is needed.
const texCache = new Map<string, THREE.CanvasTexture>();
const matCache = new Map<string, THREE.Material>();
function faceTex(text: string, fill: string, dim: boolean): THREE.CanvasTexture {
  const key = `${text}|${fill}|${dim}`;
  let t = texCache.get(key);
  if (!t) {
    const c = document.createElement("canvas");
    c.width = c.height = 160;
    const g = c.getContext("2d")!;
    g.fillStyle = fill;
    g.fillRect(0, 0, 160, 160);
    g.strokeStyle = "rgba(255,255,255,0.35)";
    g.lineWidth = 8;
    g.strokeRect(4, 4, 152, 152);
    g.fillStyle = dim ? "#8a8aa0" : "#ffffff";
    g.font = `800 ${text.length > 3 ? 54 : text.length > 2 ? 66 : 84}px Inter, Arial, sans-serif`;
    g.textAlign = "center";
    g.textBaseline = "middle";
    g.fillText(text, 80, 86);
    t = new THREE.CanvasTexture(c);
    t.colorSpace = THREE.SRGBColorSpace;
    t.anisotropy = 4;
    texCache.set(key, t);
  }
  return t;
}
function cubeMats(text: string, color: Color | "base", bars: boolean): THREE.Material[] {
  const key = `${text}|${color}|${bars}`;
  let top = matCache.get("t" + key);
  if (!top) {
    const fill = FILL[color];
    top = new THREE.MeshStandardMaterial({ map: faceTex(text, fill, color === "dim"), roughness: 0.45, metalness: 0.1 });
    matCache.set("t" + key, top);
    matCache.set("s" + key, new THREE.MeshStandardMaterial({ color: fill, roughness: 0.5, metalness: 0.1 }));
  }
  const side = matCache.get("s" + key)!;
  const front = bars ? side : top;
  return [side, side, top, side, front, side];
}

const labelCache = new Map<string, THREE.SpriteMaterial>();
function labelMat(text: string, color: string): THREE.SpriteMaterial {
  const key = `${text}|${color}`;
  let m = labelCache.get(key);
  if (!m) {
    const c = document.createElement("canvas");
    c.width = 320;
    c.height = 120;
    const g = c.getContext("2d")!;
    g.fillStyle = color;
    g.beginPath();
    g.roundRect(8, 10, 304, 100, 40);
    g.fill();
    g.fillStyle = "#ffffff";
    g.font = `800 ${text.length > 9 ? 44 : text.length > 6 ? 54 : 62}px Inter, Arial, sans-serif`;
    g.textAlign = "center";
    g.textBaseline = "middle";
    g.fillText(text, 160, 64);
    const t = new THREE.CanvasTexture(c);
    t.colorSpace = THREE.SRGBColorSpace;
    m = new THREE.SpriteMaterial({ map: t, transparent: true, depthTest: false });
    labelCache.set(key, m);
  }
  return m;
}

const str = (v: Cell) => String(v);
const num = (v: Cell) => (typeof v === "number" ? v : 1);
const boxH = (v: Cell, bars: boolean) => (bars ? 0.45 + num(v) * 0.34 : 0.6);

// Where cell (r, c) sits in the world (x, z), rows centred.
function cellXZ(viz: Viz, r: number, c: number): [number, number] {
  const R = viz.rows.length;
  const len = viz.rows[r]?.length ?? 1;
  return [(c - (len - 1) / 2) * PITCH, (r - (R - 1) / 2) * PITCH];
}

const Rig: React.FC<{ frame: number; viz: Viz }> = ({ frame, viz }) => {
  const { camera } = useThree();
  const cols = Math.max(...viz.rows.map((r) => r.length), viz.aux ? viz.aux.cells.length * 0.7 : 0);
  const rows = viz.rows.length;
  const tallest = viz.bars ? Math.max(...viz.rows.flat().map((v) => boxH(v, true))) : 0.6;
  const dist = Math.max(5, ((cols * PITCH) / 2 + 1.0) / 0.6 + rows * 0.6 + tallest * 0.35 + (viz.ptr?.length ? 1.0 : 0) + (viz.aux ? 0.6 : 0));
  const az = 0.3 * Math.sin(frame / 70);
  const el = 0.72 + 0.05 * Math.sin(frame / 95);
  const ty = tallest * 0.3;
  camera.position.set(dist * Math.sin(az) * Math.cos(el), ty + dist * Math.sin(el), dist * Math.cos(az) * Math.cos(el) + (viz.aux ? 1.2 : 0));
  camera.lookAt(0, ty, viz.aux ? 1.2 : 0);
  camera.updateProjectionMatrix();
  return null;
};

export const Scene3D: React.FC<{ frame: number; local: number; viz: Viz; prev?: Viz }> = ({ frame, local, viz, prev }) => {
  const bars = !!viz.bars;
  const t = ease(local / 9);
  const cells: React.ReactNode[] = [];

  viz.rows.forEach((row, r) =>
    row.forEach((v, c) => {
      const key = viz.rows.length === 1 ? String(c) : `${r},${c}`;
      const col: Color | "base" = viz.hi?.[key] ?? "base";
      const pv = prev?.rows[r]?.[c];
      const pcol = prev?.hi?.[key];
      const h = boxH(v, bars);
      const ph = pv !== undefined && prev?.bars ? boxH(pv, true) : h;
      const hh = ph + (h - ph) * t;
      const [x, z] = cellXZ(viz, r, c);
      const lit = col !== "base" && col !== "dim";
      const lift = lit ? 0.32 * (pcol === col ? 1 : t) : 0;
      const changed = pv !== undefined && pv !== v;
      const pop = changed ? 1 + 0.28 * Math.sin(Math.PI * Math.min(1, local / 12)) : 1;
      cells.push(
        <mesh key={`c${r}-${c}`} position={[x, hh / 2 + lift, z]} scale={[pop, pop, pop]} material={cubeMats(str(v), col, bars)}>
          <boxGeometry args={[1, hh, 1]} />
        </mesh>
      );
    })
  );

  const ptrs = (viz.ptr ?? []).map((p, i) => {
    const r = p.r ?? 0;
    const [x1, z1] = cellXZ(viz, r, p.c);
    const from = prev?.ptr?.find((q) => q.l === p.l);
    const [x0, z0] = from ? cellXZ(prev!, from.r ?? 0, from.c) : [x1, z1];
    const x = x0 + (x1 - x0) * t;
    const z = z0 + (z1 - z0) * t;
    const top = boxH(viz.rows[r]?.[p.c] ?? 0, bars) + (viz.hi?.[viz.rows.length === 1 ? String(p.c) : `${r},${p.c}`] ? 0.32 : 0);
    const y = top + 0.75 + 0.08 * Math.sin(frame / 8 + i);
    const color = FILL[p.col ?? "coral"];
    return (
      <group key={`p${p.l}`} position={[x, y, z]}>
        <sprite material={labelMat(p.l, color)} position={[0, 0.62, 0]} scale={[1.7, 0.64, 1]} renderOrder={10} />
        <mesh rotation={[Math.PI, 0, 0]} position={[0, -0.05, 0]}>
          <coneGeometry args={[0.26, 0.5, 20]} />
          <meshStandardMaterial color={color} roughness={0.4} />
        </mesh>
      </group>
    );
  });

  const auxNodes: React.ReactNode[] = [];
  if (viz.aux) {
    const R = viz.rows.length;
    const az = ((R - 1) / 2 + 1) * PITCH + 1.0;
    const n = viz.aux.cells.length;
    const ap = 0.86;
    viz.aux.cells.forEach((v, c) => {
      const col: Color | "base" = viz.hi?.[`a${c}`] ?? "base";
      const isNew = prev?.aux?.cells[c] === undefined;
      const s = isNew ? 0.55 + 0.3 * ease((local - 3) / 8) : 0.85;
      auxNodes.push(
        <mesh key={`a${c}`} position={[(c - (n - 1) / 2) * ap, 0.25 * s, az]} scale={[s, s, s]} material={cubeMats(str(v), col, false)}>
          <boxGeometry args={[1, 0.6, 1]} />
        </mesh>
      );
    });
    auxNodes.push(
      <sprite key="auxl" material={labelMat(viz.aux.label, "#4b5280")} position={viz.aux.label.length > 6 ? [0, 0.35, az + 1.15] : [-(Math.max(n, 3) * ap) / 2 - 1.05, 0.45, az]} scale={viz.aux.label.length > 6 ? [2.1, 0.79, 1] : [1.6, 0.6, 1]} renderOrder={10} />
    );
  }

  return (
    <ThreeCanvas width={WIDTH} height={CANVAS_H} camera={{ fov: 40, near: 0.1, far: 80, position: [0, 8, 10] }} style={{ background: "transparent" }}>
      <Rig frame={frame} viz={viz} />
      <fog attach="fog" args={["#0b0b12", 16, 40]} />
      <ambientLight intensity={0.85} />
      <directionalLight position={[4, 9, 7]} intensity={2.1} />
      <pointLight position={[-6, 4, 3]} intensity={25} color="#5b8dff" />
      <pointLight position={[6, 3, -2]} intensity={14} color="#e8704a" />
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.01, 0]}>
        <planeGeometry args={[60, 60]} />
        <meshStandardMaterial color="#0f0f1a" roughness={0.9} />
      </mesh>
      <gridHelper args={[40, 40, "#26263a", "#171726"]} position={[0, 0, 0]} />
      {cells}
      {ptrs}
      {auxNodes}
    </ThreeCanvas>
  );
};
