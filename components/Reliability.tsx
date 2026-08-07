"use client";

import { useRef } from "react";
import Image from "next/image";
import { gsap, useGSAP, MM_CONDITIONS, revealBatch } from "@/lib/gsap";
import { useHeadingReveal } from "@/lib/useHeadingReveal";
import { RELIABILITY_FEATURES } from "@/lib/data";

const CONTAINERS = [
  "/assets/container-white.png",
  "/assets/container-blue.png",
  "/assets/container-orange.png",
];

export default function Reliability() {
  const root = useRef<HTMLElement>(null);
  const stage = useRef<HTMLDivElement>(null);
  useHeadingReveal(root);

  useGSAP(
    () => {
      const el = root.current;
      if (!el) return;

      const mm = gsap.matchMedia();

      mm.add(MM_CONDITIONS.desktop, () => {
        const stageEl = stage.current;
        if (!stageEl) return;

        const boxes = gsap.utils.toArray<HTMLElement>(".crane-box", stageEl);
        const CONTAINER_W = 170;
        const CONTAINER_H = 72;
        const LIFT_Y = -210;

        const stageW = () => stageEl.offsetWidth;
        const pickupX = (i: number) => stageW() - CONTAINER_W - 20 - i * (CONTAINER_W + 18);
        const stackX = () => 40;
        const stackY = (i: number) => -(i * (CONTAINER_H - 4));
        // trolley spreader sits centered over a container
        const trolleyOver = (x: number) => x + CONTAINER_W / 2 - 75;

        gsap.set(boxes, { x: (i) => pickupX(i), y: 0 });
        gsap.set(".crane-trolley", { x: () => trolleyOver(pickupX(0)) });

        const tl = gsap.timeline({
          defaults: { ease: "none" },
          scrollTrigger: {
            trigger: ".crane-pin",
            start: "top top",
            end: "+=2400",
            pin: true,
            scrub: true,
            invalidateOnRefresh: true,
          },
        });

        boxes.forEach((box, i) => {
          const t = i * 4;
          // trolley travels to the pickup spot
          tl.to(
            ".crane-trolley",
            { x: () => trolleyOver(pickupX(i)), duration: 1 },
            t
          );
          // hoist the container up to the spreader
          tl.to(box, { y: LIFT_Y, duration: 1 }, t + 1);
          // carry it across to the stack
          tl.to(box, { x: stackX, duration: 1.4 }, t + 2);
          tl.to(
            ".crane-trolley",
            { x: () => trolleyOver(stackX()), duration: 1.4 },
            t + 2
          );
          // lower onto the stack
          tl.to(box, { y: () => stackY(i), duration: 1, ease: "power1.inOut" }, t + 3.4);
        });

        // park the trolley mid-rail at the end
        tl.to(".crane-trolley", { x: () => stageW() / 2 - 75, duration: 1 }, 12.6);
      });

      mm.add(`${MM_CONDITIONS.mobile}, ${MM_CONDITIONS.reduced}`, () => {
        const boxes = gsap.utils.toArray<HTMLElement>(".crane-box", el);
        // static stacked arrangement
        gsap.set(boxes, {
          x: 20,
          y: (i) => -(i * 60),
        });
        if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
          return;
        }
        gsap.fromTo(
          boxes,
          { opacity: 0, yPercent: -40 },
          {
            opacity: 1,
            yPercent: 0,
            duration: 0.8,
            ease: "power3.out",
            stagger: 0.18,
            scrollTrigger: { trigger: stage.current, start: "top 80%", once: true },
          }
        );
      });

      if (!window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
        revealBatch(".reliability-card");
      }

      return () => mm.revert();
    },
    { scope: root }
  );

  return (
    <section ref={root} className="border-t hairline">
      <div className="crane-pin flex min-h-[100svh] flex-col justify-center overflow-hidden">
        <div className="mx-auto w-full max-w-[1440px] px-5 pt-20 md:px-10">
          <p className="eyebrow mb-4">Operations</p>
          <h2
            data-split
            className="display max-w-5xl text-4xl uppercase md:text-7xl"
          >
            Reliability at every milestone
          </h2>
        </div>

        {/* crane stage */}
        <div
          ref={stage}
          className="relative mx-auto mt-10 h-[300px] w-full max-w-[1440px] px-5 md:mt-14 md:h-[380px] md:px-10"
        >
          <Image
            src="/assets/crane-rail.png"
            alt=""
            width={1600}
            height={120}
            className="absolute left-0 top-0 h-[44px] w-full object-cover"
          />
          <Image
            src="/assets/crane-trolley.png"
            alt=""
            width={300}
            height={380}
            className="crane-trolley absolute left-0 top-[30px] hidden h-auto w-[150px] will-change-transform md:block"
          />
          {CONTAINERS.map((src, i) => (
            <Image
              key={src}
              src={src}
              alt=""
              width={520}
              height={220}
              className="crane-box absolute bottom-[24px] left-0 h-auto w-[170px] will-change-transform"
              style={{ zIndex: 3 - i }}
            />
          ))}
          {/* ground */}
          <div className="absolute bottom-[22px] left-0 right-0 border-b-2 border-white/15" />
        </div>
      </div>

      <div className="mx-auto max-w-[1440px] px-5 pb-24 pt-16 md:px-10 md:pb-36">
        <div className="grid grid-cols-1 gap-5 md:grid-cols-3">
          {RELIABILITY_FEATURES.map((f, i) => (
            <article key={f.title} className="reliability-card card">
              <span className="eyebrow text-accent">0{i + 1}</span>
              <h3 className="display mb-3 mt-4 text-xl">{f.title}</h3>
              <p className="text-sm leading-relaxed text-muted">
                {f.description}
              </p>
            </article>
          ))}
        </div>
      </div>
    </section>
  );
}
