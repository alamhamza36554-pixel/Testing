"use client";

import { useRef } from "react";
import Image from "next/image";
import { gsap, useGSAP, MM_CONDITIONS, revealBatch } from "@/lib/gsap";
import { useHeadingReveal } from "@/lib/useHeadingReveal";
import { WHY_US } from "@/lib/data";
import ServiceIcon from "@/components/ServiceIcon";

const CLOUDS = [
  { src: "/assets/cloud-1.png", cls: "left-[-15%] top-[15%] w-[55vw]", speed: 60 },
  { src: "/assets/cloud-2.png", cls: "right-[-20%] top-[5%] w-[65vw]", speed: 110 },
  { src: "/assets/cloud-1.png", cls: "left-[20%] top-[55%] w-[50vw]", speed: 160 },
  { src: "/assets/cloud-2.png", cls: "right-[-5%] top-[70%] w-[45vw]", speed: 90 },
  { src: "/assets/cloud-1.png", cls: "left-[-10%] top-[85%] w-[60vw]", speed: 200 },
];

export default function WhyUs() {
  const root = useRef<HTMLElement>(null);
  useHeadingReveal(root);

  useGSAP(
    () => {
      const el = root.current;
      if (!el) return;

      const mm = gsap.matchMedia();

      mm.add(MM_CONDITIONS.desktop, () => {
        const tl = gsap.timeline({
          defaults: { ease: "none" },
          scrollTrigger: {
            trigger: ".plane-pin",
            start: "top top",
            end: "+=2200",
            pin: true,
            scrub: true,
            invalidateOnRefresh: true,
          },
        });

        // plane climbs from below the fold to above, with gentle drift
        tl.fromTo(
          ".plane-wrap",
          { yPercent: 120, xPercent: -6 },
          { yPercent: -140, xPercent: 6, duration: 10 },
          0
        );
        tl.fromTo(".plane-img", { rotate: -3 }, { rotate: 3, duration: 10 }, 0);

        // clouds fall past at different speeds (parallax depth)
        gsap.utils.toArray<HTMLElement>(".plane-cloud", el).forEach((cloud, i) => {
          tl.fromTo(
            cloud,
            { yPercent: -30 },
            { yPercent: (CLOUDS[i]?.speed ?? 100) * 0.9, duration: 10 },
            0
          );
        });

        // heading fades in as the plane passes mid-flight
        tl.fromTo(
          ".plane-heading",
          { opacity: 0, scale: 0.96 },
          { opacity: 1, scale: 1, duration: 3, ease: "power1.out" },
          3
        );
      });

      mm.add(`${MM_CONDITIONS.mobile}, ${MM_CONDITIONS.reduced}`, () => {
        gsap.set(".plane-heading", { opacity: 1, scale: 1 });
        gsap.fromTo(
          ".plane-wrap",
          { y: 80, opacity: 0 },
          {
            y: 0,
            opacity: 1,
            duration: 1.2,
            ease: "power3.out",
            scrollTrigger: { trigger: ".plane-pin", start: "top 70%", once: true },
          }
        );
      });

      if (!window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
        revealBatch(".why-card");
      }

      return () => mm.revert();
    },
    { scope: root }
  );

  return (
    <section id="why-us" ref={root} className="border-t hairline">
      {/* pinned flight scene */}
      <div className="plane-pin relative flex h-[100svh] items-center justify-center overflow-hidden">
        {CLOUDS.map((c, i) => (
          <Image
            key={i}
            src={c.src}
            alt=""
            width={900}
            height={500}
            className={`plane-cloud pointer-events-none absolute h-auto opacity-70 will-change-transform ${c.cls}`}
            style={{ zIndex: i % 2 === 0 ? 1 : 3 }}
          />
        ))}

        <div className="plane-wrap absolute left-1/2 z-[2] w-[160px] -translate-x-1/2 will-change-transform md:w-[220px]">
          {/* blur trail */}
          <Image
            src="/assets/plane-top.png"
            alt=""
            width={520}
            height={640}
            className="absolute left-0 top-[60px] h-auto w-full opacity-30 blur-md"
          />
          <Image
            src="/assets/plane-top.png"
            alt=""
            width={520}
            height={640}
            className="plane-img relative h-auto w-full"
          />
        </div>

        <div className="plane-heading relative z-[4] px-5 text-center">
          <p className="eyebrow mb-5">Why us</p>
          <h2 className="display mx-auto max-w-4xl text-4xl uppercase md:text-6xl">
            Logistics that works as hard as you do.
          </h2>
        </div>

        <div className="pointer-events-none absolute inset-0 z-[3] bg-gradient-to-b from-ink via-transparent to-ink" />
      </div>

      {/* value cards */}
      <div className="mx-auto max-w-[1440px] px-5 pb-24 pt-10 md:px-10 md:pb-36">
        <div className="grid grid-cols-1 gap-5 md:grid-cols-2 lg:grid-cols-3">
          {WHY_US.map((w) => (
            <article key={w.title} className="why-card card">
              <ServiceIcon name={w.icon} />
              <h3 className="display mb-3 text-xl">{w.title}</h3>
              <p className="text-sm leading-relaxed text-muted">
                {w.description}
              </p>
            </article>
          ))}
        </div>
      </div>
    </section>
  );
}
