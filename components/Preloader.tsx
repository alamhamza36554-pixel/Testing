"use client";

import { useRef, useState } from "react";
import Image from "next/image";
import { gsap, useGSAP } from "@/lib/gsap";
import { COUNTRIES, SERVICES_SHORT } from "@/lib/data";

declare global {
  interface Window {
    __preloaderDone?: boolean;
  }
}

function finish() {
  window.__preloaderDone = true;
  // dispatch async so listeners never run inside this component's GSAP
  // context (which would scope their selector strings to the preloader)
  setTimeout(() => window.dispatchEvent(new CustomEvent("preloader:done")), 0);
}

export default function Preloader() {
  const root = useRef<HTMLDivElement>(null);
  const [gone, setGone] = useState(false);

  useGSAP(
    () => {
      const el = root.current;
      if (!el) return;

      if (sessionStorage.getItem("preloader-seen")) {
        setGone(true);
        finish();
        return;
      }
      sessionStorage.setItem("preloader-seen", "1");

      const reduced = window.matchMedia(
        "(prefers-reduced-motion: reduce)"
      ).matches;

      if (reduced) {
        gsap.to(el, {
          opacity: 0,
          duration: 0.6,
          delay: 0.8,
          onComplete: () => {
            setGone(true);
            finish();
          },
        });
        return;
      }

      document.documentElement.style.overflow = "hidden";

      const countries = gsap.utils.toArray<HTMLElement>(".pl-country", el);
      const services = gsap.utils.toArray<HTMLElement>(".pl-service", el);
      const counter = el.querySelector<HTMLElement>(".pl-counter");
      const map = el.querySelector<HTMLElement>(".pl-map");

      const DURATION = 2.8;
      const tl = gsap.timeline({
        onComplete: () => {
          document.documentElement.style.overflow = "";
          setGone(true);
          finish();
        },
      });

      // counter 00 -> 100
      const num = { v: 0 };
      tl.to(
        num,
        {
          v: 100,
          duration: DURATION,
          ease: "power2.inOut",
          onUpdate: () => {
            if (counter)
              counter.textContent = String(Math.round(num.v)).padStart(2, "0");
          },
        },
        0
      );

      // country names cycle
      const per = DURATION / countries.length;
      countries.forEach((c, i) => {
        tl.fromTo(
          c,
          { opacity: 0, y: 14 },
          { opacity: 1, y: 0, duration: per * 0.35, ease: "power2.out" },
          i * per
        );
        if (i < countries.length - 1) {
          tl.to(
            c,
            { opacity: 0, y: -14, duration: per * 0.3, ease: "power2.in" },
            i * per + per * 0.65
          );
        }
      });

      // service names flash in sequence
      const sper = DURATION / services.length;
      services.forEach((s, i) => {
        tl.fromTo(
          s,
          { opacity: 0.15 },
          { opacity: 1, duration: sper * 0.4, ease: "none" },
          i * sper
        ).to(
          s,
          { opacity: 0.35, duration: sper * 0.4, ease: "none" },
          i * sper + sper * 0.5
        );
      });

      // map slow breathe during load
      tl.fromTo(
        map,
        { scale: 0.92, opacity: 0.5 },
        { scale: 1, opacity: 1, duration: DURATION, ease: "none" },
        0
      );

      // outro: map scales up + fades, curtain wipe
      tl.to(map, { scale: 1.4, opacity: 0, duration: 0.7, ease: "power3.in" });
      tl.to(
        [".pl-country-wrap", ".pl-services", ".pl-counter-wrap"],
        { opacity: 0, duration: 0.4, ease: "power2.in" },
        "<"
      );
      tl.to(el, {
        clipPath: "inset(0% 0% 100% 0%)",
        duration: 0.9,
        ease: "power4.inOut",
      });
    },
    { scope: root }
  );

  if (gone) return null;

  return (
    <div
      ref={root}
      className="fixed inset-0 z-[100] flex flex-col items-center justify-center bg-ink"
      style={{ clipPath: "inset(0% 0% 0% 0%)" }}
      aria-hidden="true"
    >
      <Image
        src="/assets/world-map-dots.png"
        alt=""
        width={1400}
        height={700}
        priority
        className="pl-map w-[min(80vw,900px)] opacity-0"
      />

      <div className="pl-country-wrap absolute inset-0 flex items-center justify-center">
        <div className="relative h-16 w-full">
          {COUNTRIES.map((c) => (
            <span
              key={c}
              className="pl-country display absolute inset-0 flex items-center justify-center text-4xl uppercase opacity-0 md:text-6xl"
            >
              {c}
            </span>
          ))}
        </div>
      </div>

      <div className="pl-counter-wrap absolute bottom-8 right-8 md:bottom-12 md:right-14">
        <span className="pl-counter display text-5xl text-white/90 md:text-7xl">
          00
        </span>
      </div>

      <div className="pl-services absolute bottom-10 left-8 flex max-w-[60vw] flex-wrap gap-x-4 gap-y-1 md:bottom-14 md:left-14">
        {SERVICES_SHORT.map((s) => (
          <span
            key={s}
            className="pl-service eyebrow whitespace-nowrap opacity-15"
          >
            {s}
          </span>
        ))}
      </div>
    </div>
  );
}
