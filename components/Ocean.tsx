"use client";

import { useRef } from "react";
import Image from "next/image";
import { gsap, useGSAP } from "@/lib/gsap";
import { useHeadingReveal } from "@/lib/useHeadingReveal";

export default function Ocean() {
  const root = useRef<HTMLElement>(null);
  useHeadingReveal(root);

  useGSAP(
    () => {
      if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;

      // ship drifts diagonally across the section while scrolling
      gsap.fromTo(
        ".ocean-ship",
        { x: -460, y: 70, rotate: -3 },
        {
          x: () => window.innerWidth + 120,
          y: -70,
          rotate: 2,
          ease: "none",
          scrollTrigger: {
            trigger: root.current,
            start: "top bottom",
            end: "bottom top",
            scrub: 1.2,
            invalidateOnRefresh: true,
          },
        }
      );

      gsap.fromTo(
        ".ocean-copy > *",
        { y: 50, opacity: 0 },
        {
          y: 0,
          opacity: 1,
          duration: 1,
          ease: "power3.out",
          stagger: 0.12,
          scrollTrigger: { trigger: ".ocean-copy", start: "top 80%", once: true },
        }
      );
    },
    { scope: root }
  );

  return (
    <section
      ref={root}
      className="relative min-h-[90svh] overflow-hidden border-t hairline"
    >
      {/* looping wave video with animated-gradient fallback behind it */}
      <div className="ocean-fallback absolute inset-0" />
      <video
        className="absolute inset-0 h-full w-full object-cover opacity-60"
        autoPlay
        muted
        loop
        playsInline
        poster="/assets/ocean-poster.jpg"
        onError={(e) => {
          (e.target as HTMLVideoElement).style.display = "none";
        }}
      >
        <source src="/assets/ocean.mp4" type="video/mp4" />
      </video>
      <div className="absolute inset-0 bg-gradient-to-b from-ink via-ink/40 to-ink" />

      {/* drifting top-down cargo ship */}
      <div className="ocean-ship pointer-events-none absolute left-0 top-[16%] w-[280px] opacity-80 will-change-transform md:w-[420px]">
        <Image
          src="/assets/ship-top.png"
          alt=""
          width={980}
          height={360}
          className="h-auto w-full"
        />
      </div>

      <div className="relative mx-auto flex min-h-[90svh] max-w-[1440px] items-end px-5 pb-24 pt-40 md:px-10 md:pb-32">
        <div className="ocean-copy max-w-2xl">
          <p className="eyebrow mb-5">Ocean freight</p>
          <h2 data-split className="display mb-8 text-4xl uppercase md:text-6xl">
            Calm operators for rough waters
          </h2>
          <p className="mb-5 max-w-xl leading-relaxed text-white/80">
            Schedules slip, vessels roll, and carriers overbook — that&apos;s
            the reality of sea freight. Our job is making sure none of it
            becomes your problem.
          </p>
          <p className="max-w-xl leading-relaxed text-muted">
            Structured carrier selection, protected allocations on core lanes
            and proactive exception handling keep your FCL, LCL and specialised
            cargo moving — with every milestone visible in one portal.
          </p>
        </div>
      </div>
    </section>
  );
}
