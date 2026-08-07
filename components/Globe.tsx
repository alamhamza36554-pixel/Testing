"use client";

import { useEffect, useRef } from "react";

/**
 * Canvas-rendered rotating dotted globe with an ember horizon glow,
 * projected country marker chips and orbital arc trails.
 * Pure 2D canvas — no WebGL dependency. Pauses offscreen, renders a
 * single static frame under prefers-reduced-motion.
 */

type Marker = { name: string; lat: number; lon: number };

const MARKERS: Marker[] = [
  { name: "UK", lat: 54, lon: -2 },
  { name: "Germany", lat: 51, lon: 10 },
  { name: "Spain", lat: 40, lon: -4 },
  { name: "Italy", lat: 42.8, lon: 12.5 },
  { name: "China", lat: 35, lon: 104 },
  { name: "Hong Kong", lat: 22.3, lon: 114.2 },
  { name: "Australia", lat: -25, lon: 134 },
  { name: "USA", lat: 39, lon: -98 },
];

// crude elliptical land blobs (latCenter, lonCenter, latRadius, lonRadius)
const LAND: Array<[number, number, number, number]> = [
  [50, -100, 22, 38], // north america
  [63, -42, 8, 10], // greenland
  [-20, -60, 32, 22], // south america
  [2, -22, 12, 10], // atlantic bulge of s.america/africa gap — skip? keep small
  [8, 20, 28, 24], // africa (north half)
  [-18, 25, 20, 16], // africa (south half)
  [52, 18, 14, 26], // europe
  [55, 80, 20, 44], // russia/siberia
  [32, 92, 18, 26], // china/east asia
  [22, 74, 12, 10], // india
  [2, 112, 10, 22], // indonesia/se asia
  [-25, 134, 12, 18], // australia
  [36, 138, 6, 5], // japan
  [-41, 172, 5, 5], // new zealand
];

function isLand(lat: number, lon: number) {
  for (const [clat, clon, rlat, rlon] of LAND) {
    let dlon = lon - clon;
    if (dlon > 180) dlon -= 360;
    if (dlon < -180) dlon += 360;
    const x = dlon / rlon;
    const y = (lat - clat) / rlat;
    if (x * x + y * y <= 1) return true;
  }
  return false;
}

const DEG = Math.PI / 180;

function toVec(lat: number, lon: number) {
  const la = lat * DEG;
  const lo = lon * DEG;
  return {
    x: Math.cos(la) * Math.sin(lo),
    y: Math.sin(la),
    z: Math.cos(la) * Math.cos(lo),
  };
}

export default function Globe({ className = "" }: { className?: string }) {
  const wrapRef = useRef<HTMLDivElement>(null);
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const chipRefs = useRef<(HTMLDivElement | null)[]>([]);

  useEffect(() => {
    const canvas = canvasRef.current;
    const wrap = wrapRef.current;
    if (!canvas || !wrap) return;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    const reduced = window.matchMedia(
      "(prefers-reduced-motion: reduce)"
    ).matches;

    // dot field over land, ~2.8° spacing adjusted by latitude
    const dots: { x: number; y: number; z: number }[] = [];
    for (let lat = -78; lat <= 78; lat += 2.3) {
      const step = 2.3 / Math.max(0.25, Math.cos(lat * DEG));
      for (let lon = -180; lon < 180; lon += step) {
        if (isLand(lat, lon)) dots.push(toVec(lat, lon));
      }
    }

    // star field (fixed positions in canvas space)
    const stars = Array.from({ length: 90 }, (_, i) => ({
      // deterministic pseudo-random spread
      x: ((i * 733) % 997) / 997,
      y: ((i * 271) % 883) / 883,
      r: 0.4 + ((i * 97) % 10) / 12,
      a: 0.2 + ((i * 53) % 10) / 18,
    }));

    const markerVecs = MARKERS.map((m) => toVec(m.lat, m.lon));

    const TILT = -0.32; // lean the axis like the reference
    let rot = -0.2; // start with Europe/Africa facing the viewer
    let raf = 0;
    let running = true;
    let last = performance.now();

    const size = () => {
      const dpr = Math.min(2, window.devicePixelRatio || 1);
      const w = wrap.clientWidth;
      const h = wrap.clientHeight;
      canvas.width = w * dpr;
      canvas.height = h * dpr;
      canvas.style.width = `${w}px`;
      canvas.style.height = `${h}px`;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      return { w, h };
    };

    let { w, h } = size();
    const onResize = () => {
      ({ w, h } = size());
      draw(0);
    };
    window.addEventListener("resize", onResize);

    const rotate = (v: { x: number; y: number; z: number }) => {
      // spin around Y, then tilt around Z
      const x1 = v.x * Math.cos(rot) + v.z * Math.sin(rot);
      const z1 = -v.x * Math.sin(rot) + v.z * Math.cos(rot);
      const x2 = x1 * Math.cos(TILT) - v.y * Math.sin(TILT);
      const y2 = x1 * Math.sin(TILT) + v.y * Math.cos(TILT);
      return { x: x2, y: y2, z: z1 };
    };

    const draw = (dt: number) => {
      rot += dt * 0.055;

      const R = Math.min(w, h) * 0.44;
      const cx = w * 0.5;
      const cy = h * 0.48;

      ctx.clearRect(0, 0, w, h);

      // stars
      for (const s of stars) {
        ctx.globalAlpha = s.a;
        ctx.fillStyle = "#ffffff";
        ctx.beginPath();
        ctx.arc(s.x * w, s.y * h, s.r, 0, Math.PI * 2);
        ctx.fill();
      }
      ctx.globalAlpha = 1;

      // atmosphere glow
      const atmo = ctx.createRadialGradient(cx, cy, R * 0.75, cx, cy, R * 1.45);
      atmo.addColorStop(0, "rgba(38,60,220,0.32)");
      atmo.addColorStop(0.6, "rgba(28,40,150,0.10)");
      atmo.addColorStop(1, "rgba(0,0,0,0)");
      ctx.fillStyle = atmo;
      ctx.beginPath();
      ctx.arc(cx, cy, R * 1.45, 0, Math.PI * 2);
      ctx.fill();

      // dark sphere body
      const body = ctx.createRadialGradient(
        cx - R * 0.4,
        cy - R * 0.45,
        R * 0.1,
        cx,
        cy,
        R
      );
      body.addColorStop(0, "#101638");
      body.addColorStop(0.65, "#080b20");
      body.addColorStop(1, "#04050f");
      ctx.fillStyle = body;
      ctx.beginPath();
      ctx.arc(cx, cy, R, 0, Math.PI * 2);
      ctx.fill();

      // ember sunrise crescent hugging the upper-left limb
      const limbX = cx + R * Math.cos(Math.PI * 1.25);
      const limbY = cy + R * Math.sin(Math.PI * 1.25);
      ctx.save();
      ctx.beginPath();
      ctx.arc(cx, cy, R + 1, 0, Math.PI * 2);
      ctx.clip();
      const rim = ctx.createRadialGradient(
        limbX,
        limbY,
        R * 0.02,
        limbX,
        limbY,
        R * 1.15
      );
      rim.addColorStop(0, "rgba(255,170,80,0.95)");
      rim.addColorStop(0.25, "rgba(255,120,40,0.45)");
      rim.addColorStop(0.55, "rgba(210,80,30,0.12)");
      rim.addColorStop(1, "rgba(0,0,0,0)");
      ctx.fillStyle = rim;
      ctx.fillRect(cx - R * 2, cy - R * 2, R * 4, R * 4);
      ctx.restore();

      // bright rim strokes tracing the limb
      ctx.save();
      ctx.strokeStyle = "rgba(255,170,90,0.95)";
      ctx.lineWidth = 2.2;
      ctx.shadowColor = "rgba(255,130,50,1)";
      ctx.shadowBlur = 26;
      ctx.beginPath();
      ctx.arc(cx, cy, R, Math.PI * 0.92, Math.PI * 1.68);
      ctx.stroke();
      ctx.strokeStyle = "rgba(255,200,140,0.5)";
      ctx.lineWidth = 5;
      ctx.shadowBlur = 44;
      ctx.beginPath();
      ctx.arc(cx, cy, R + 2, Math.PI * 1.02, Math.PI * 1.55);
      ctx.stroke();
      ctx.restore();

      // land dots
      for (const d of dots) {
        const p = rotate(d);
        if (p.z < 0.02) continue;
        const px = cx + p.x * R;
        const py = cy - p.y * R;
        // light from upper-left
        const lit = Math.max(0, -p.x * 0.55 + p.y * 0.45 + p.z * 0.55);
        const a = 0.34 + lit * 0.6;
        ctx.globalAlpha = Math.min(0.95, a);
        ctx.fillStyle = lit > 0.7 ? "#ffe3c4" : "#ccd6ff";
        ctx.beginPath();
        ctx.arc(px, py, 1.15 + p.z * 0.6, 0, Math.PI * 2);
        ctx.fill();
      }
      ctx.globalAlpha = 1;

      // markers + chips + trails
      MARKERS.forEach((m, i) => {
        const p = rotate(markerVecs[i]);
        const chip = chipRefs.current[i];
        const px = cx + p.x * R;
        const py = cy - p.y * R;
        const visible = p.z > 0.12;

        if (visible) {
          // ember trail arcing off the surface
          ctx.save();
          ctx.strokeStyle = "rgba(255,130,50,0.7)";
          ctx.lineWidth = 1.4;
          ctx.shadowColor = "rgba(255,130,50,0.8)";
          ctx.shadowBlur = 6;
          ctx.beginPath();
          ctx.moveTo(px, py);
          ctx.quadraticCurveTo(
            px - 18 - p.z * 14,
            py - 26 - p.z * 10,
            px - 44 - p.z * 22,
            py - 30 - p.z * 6
          );
          ctx.stroke();
          ctx.restore();

          // marker dot
          ctx.fillStyle = "#ff7a29";
          ctx.beginPath();
          ctx.rect(px - 2.6, py - 2.6, 5.2, 5.2);
          ctx.fill();
        }

        if (chip) {
          chip.style.opacity = visible ? String(Math.min(1, p.z * 2.4)) : "0";
          chip.style.transform = `translate(${px + 10}px, ${py - 26}px)`;
        }
      });
    };

    if (reduced) {
      draw(0);
      window.removeEventListener("resize", onResize);
      window.addEventListener("resize", () => draw(0));
      return () => window.removeEventListener("resize", onResize);
    }

    const loop = (now: number) => {
      const dt = Math.min(0.05, (now - last) / 1000);
      last = now;
      if (running) draw(dt);
      raf = requestAnimationFrame(loop);
    };
    raf = requestAnimationFrame(loop);

    const io = new IntersectionObserver(
      ([entry]) => {
        running = entry.isIntersecting;
        last = performance.now();
      },
      { threshold: 0 }
    );
    io.observe(wrap);

    return () => {
      cancelAnimationFrame(raf);
      io.disconnect();
      window.removeEventListener("resize", onResize);
    };
  }, []);

  return (
    <div ref={wrapRef} className={`pointer-events-none relative ${className}`}>
      <canvas ref={canvasRef} className="absolute inset-0" />
      {MARKERS.map((m, i) => (
        <div
          key={m.name}
          ref={(el) => {
            chipRefs.current[i] = el;
          }}
          className="absolute left-0 top-0 bg-[#0c0e1a]/90 px-2.5 py-1 font-mono text-[10px] font-bold uppercase tracking-[0.12em] text-white opacity-0 transition-opacity duration-300 will-change-transform"
        >
          {m.name}
        </div>
      ))}
    </div>
  );
}
