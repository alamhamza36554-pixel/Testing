"use client";

import { useRef } from "react";
import Image from "next/image";
import { gsap, useGSAP, MM_CONDITIONS } from "@/lib/gsap";
import { useHeadingReveal } from "@/lib/useHeadingReveal";

const STATS = [
  { value: 2500, suffix: "+", label: "shipments per month", format: "int" },
  { value: 98.2, suffix: "%", label: "on-time rate", format: "dec" },
  { value: 8, suffix: "+", label: "years in operation", format: "int" },
];

export default function StatsTruck() {
  const root = useRef<HTMLElement>(null);
  useHeadingReveal(root);

  useGSAP(
    () => {
      const el = root.current;
      if (!el) return;

      // stat counters — play once when visible, on every breakpoint
      gsap.utils.toArray<HTMLElement>(".stat-num", el).forEach((node) => {
        const target = parseFloat(node.dataset.value || "0");
        const isDec = node.dataset.format === "dec";
        const num = { v: 0 };
        gsap.to(num, {
          v: target,
          duration: 2,
          ease: "power2.out",
          scrollTrigger: { trigger: node, start: "top 85%", once: true },
          onUpdate: () => {
            node.textContent = isDec
              ? num.v.toFixed(1)
              : Math.round(num.v).toLocaleString("en-US");
          },
        });
      });

      const mm = gsap.matchMedia();

      // ---- desktop: pinned, scrubbed assembly scene ----
      mm.add(MM_CONDITIONS.desktop, () => {
        const speedo = el.querySelector<HTMLElement>(".speedo-value");
        const wheels = gsap.utils.toArray<HTMLElement>(".truck-wheel", el);

        const tl = gsap.timeline({
          defaults: { ease: "none" },
          scrollTrigger: {
            trigger: el,
            start: "top top",
            end: "+=2600",
            pin: true,
            scrub: true,
            invalidateOnRefresh: true,
            onUpdate: (self) => {
              if (!speedo) return;
              const kmh = Math.min(
                110,
                Math.round(Math.abs(self.getVelocity()) / 18)
              );
              speedo.textContent = String(kmh);
            },
          },
        });

        const off = () => window.innerWidth * 1.15;
        const stageEl = el.querySelector<HTMLElement>(".assembly-stage");
        // where the container hovers while the stacker holds it
        const carryX = () => (stageEl?.offsetWidth ?? 1200) * 0.42;
        const LIFT = -110;

        // 1. cab drives in from the left
        tl.fromTo(".truck-group", { x: () => -off() }, { x: 0, duration: 3 }, 0);
        tl.fromTo(wheels, { rotation: 0 }, { rotation: 900, duration: 3 }, 0);

        // 2. reach stacker enters from the right, container at its spreader
        tl.fromTo(".stacker", { x: () => off() }, { x: 0, duration: 2 }, 3);
        tl.fromTo(
          ".drop-container",
          { x: () => off() + carryX(), y: LIFT },
          { x: carryX, y: LIFT, duration: 2 },
          3
        );

        // 3. boom swings the container over the chassis, then lowers it
        tl.to(".drop-container", { x: 0, duration: 1.2 }, 5.2);
        tl.to(".drop-container", { y: 0, duration: 1.4, ease: "power1.inOut" }, 6.6);
        tl.to(".truck-group", { y: 4, duration: 0.2 }, 7.8);
        tl.to(".truck-group", { y: 0, duration: 0.3 }, 8);

        // 4. stacker exits
        tl.to(".stacker", { x: () => off(), duration: 1.6 }, 8.2);

        // 5. the assembled truck drives off
        tl.to([".truck-group", ".drop-container"], { x: () => off(), duration: 2.6 }, 9.8);
        tl.to(wheels, { rotation: "+=900", duration: 2.6 }, 9.8);
      });

      // ---- mobile / reduced motion: simple fade-slide sequence ----
      mm.add(`${MM_CONDITIONS.mobile}, ${MM_CONDITIONS.reduced}`, () => {
        gsap.set([".truck-group", ".stacker", ".drop-container"], {
          clearProps: "transform",
        });
        const seq = gsap.timeline({
          scrollTrigger: { trigger: ".assembly-stage", start: "top 80%", once: true },
        });
        seq
          .fromTo(
            ".truck-group",
            { x: -80, opacity: 0 },
            { x: 0, opacity: 1, duration: 0.9, ease: "power3.out" }
          )
          .fromTo(
            ".drop-container",
            { y: -60, opacity: 0 },
            { y: 0, opacity: 1, duration: 0.8, ease: "power3.out" },
            0.4
          )
          .fromTo(
            ".stacker",
            { x: 80, opacity: 0 },
            { x: 0, opacity: 0.35, duration: 0.8, ease: "power3.out" },
            0.5
          );
      });

      return () => mm.revert();
    },
    { scope: root }
  );

  return (
    <section ref={root} className="relative overflow-hidden border-t hairline">
      <div className="glow glow-blue left-1/2 top-0 h-[40vh] w-[70vw] -translate-x-1/2 opacity-50" />

      <div className="mx-auto flex min-h-[100svh] max-w-[1440px] flex-col justify-center px-5 py-20 md:px-10">
        <p className="eyebrow mb-4">The numbers</p>
        <h2 data-split className="display max-w-4xl text-3xl uppercase md:text-5xl">
          From countless journeys, clarity emerges
        </h2>

        <div className="mt-12 grid grid-cols-1 gap-8 border-y hairline py-8 sm:grid-cols-3 md:mt-16">
          {STATS.map((s) => (
            <div key={s.label}>
              <div className="display text-5xl md:text-6xl">
                <span
                  className="stat-num"
                  data-value={s.value}
                  data-format={s.format}
                >
                  0
                </span>
                <span className="text-accent">{s.suffix}</span>
              </div>
              <p className="mt-2 text-sm text-muted">{s.label}</p>
            </div>
          ))}
        </div>

        {/* assembly scene */}
        <div className="assembly-stage relative mt-10 h-[280px] w-full md:mt-14 md:h-[400px]">
          {/* road */}
          <div className="absolute bottom-[26px] left-[-10%] right-[-10%] border-b-2 border-white/15" />
          <div className="absolute bottom-[10px] left-[-10%] right-[-10%] border-b hairline border-dashed" />

          {/* speedometer */}
          <div className="absolute right-0 top-0 hidden items-baseline gap-2 rounded-xl border hairline bg-white/[0.03] px-5 py-3 md:flex">
            <span className="speedo-value display text-4xl tabular-nums">0</span>
            <span className="eyebrow">km/h</span>
          </div>

          {/* truck: cab + wheels */}
          <div className="truck-group absolute bottom-[24px] left-[4%] h-[200px] w-[640px] max-w-[90vw] will-change-transform md:h-[260px] md:w-[820px]">
            {/* chassis rail the container lands on */}
            <div className="absolute bottom-[36px] left-0 right-[150px] h-[14px] rounded bg-[#2c2e34] md:right-[190px]" />
            <Image
              src="/assets/truck-cab.png"
              alt=""
              width={560}
              height={400}
              className="absolute bottom-[10px] right-0 h-auto w-[200px] md:w-[260px]"
            />
            <Image
              src="/assets/wheel.png"
              alt=""
              width={240}
              height={240}
              className="truck-wheel absolute bottom-0 right-[24px] h-auto w-[52px] will-change-transform md:w-[66px]"
            />
            <Image
              src="/assets/wheel.png"
              alt=""
              width={240}
              height={240}
              className="truck-wheel absolute bottom-0 right-[92px] h-auto w-[52px] will-change-transform md:w-[118px] md:right-[118px]"
            />
            <Image
              src="/assets/wheel.png"
              alt=""
              width={240}
              height={240}
              className="truck-wheel absolute bottom-0 left-[30px] h-auto w-[52px] will-change-transform md:w-[66px]"
            />
            <Image
              src="/assets/wheel.png"
              alt=""
              width={240}
              height={240}
              className="truck-wheel absolute bottom-0 left-[96px] h-auto w-[52px] will-change-transform md:left-[104px] md:w-[66px]"
            />
          </div>

          {/* container that gets lowered onto the chassis */}
          <Image
            src="/assets/truck-container.png"
            alt=""
            width={900}
            height={340}
            className="drop-container absolute bottom-[74px] left-[4%] h-auto w-[400px] max-w-[62vw] will-change-transform md:bottom-[76px] md:w-[540px]"
          />

          {/* reach stacker */}
          <Image
            src="/assets/reach-stacker.png"
            alt=""
            width={700}
            height={520}
            className="stacker absolute bottom-[24px] right-[2%] hidden h-auto w-[340px] will-change-transform md:block md:w-[420px]"
          />
        </div>
      </div>
    </section>
  );
}
