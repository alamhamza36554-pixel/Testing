"use client";

import { useRef } from "react";
import Link from "next/link";
import { gsap, useGSAP } from "@/lib/gsap";
import Globe from "@/components/Globe";

const LINES = [["Every"], ["leg", "of", "the"], ["journey"]];

export default function Hero() {
  const root = useRef<HTMLElement>(null);

  useGSAP(
    () => {
      const reduced = window.matchMedia(
        "(prefers-reduced-motion: reduce)"
      ).matches;

      // resolve targets now — play() may run from an event listener where
      // selector strings could be scoped to a foreign GSAP context
      const q = gsap.utils.selector(root);
      const words = q(".hero-word");
      const eyebrow = q(".hero-eyebrow");
      const sub = q(".hero-sub");
      const cta = q(".hero-cta");
      const globe = q(".hero-globe");

      let played = false;
      const play = () => {
        if (played) return;
        played = true;
        if (reduced) {
          gsap.set([...words, ...eyebrow, ...sub, ...cta, ...globe], {
            y: 0,
            opacity: 1,
          });
          return;
        }
        const tl = gsap.timeline({ defaults: { ease: "power4.out" } });
        tl.fromTo(
          globe,
          { opacity: 0, scale: 1.06 },
          { opacity: 1, scale: 1, duration: 1.8, ease: "power2.out" },
          0
        )
          .fromTo(
            eyebrow,
            { y: 20, opacity: 0 },
            { y: 0, opacity: 1, duration: 0.8 },
            0.2
          )
          .fromTo(
            words,
            { yPercent: 110 },
            { yPercent: 0, duration: 1.2, stagger: 0.09 },
            0.3
          )
          .fromTo(
            [...sub, ...cta],
            { y: 30, opacity: 0 },
            { y: 0, opacity: 1, duration: 1, stagger: 0.12 },
            0.9
          );
      };

      let pollId = 0;
      let failsafeId = 0;
      if (window.__preloaderDone) {
        play();
      } else {
        window.addEventListener("preloader:done", play, { once: true });
        // safety nets: the event can be missed if React remounts the tree
        // (hydration fallback), so poll the flag and hard-cap the wait
        pollId = window.setInterval(() => {
          if (window.__preloaderDone) {
            clearInterval(pollId);
            play();
          }
        }, 250);
        failsafeId = window.setTimeout(play, 7000);
      }

      if (!reduced) {
        // slight parallax: globe recedes as you scroll
        gsap.to(".hero-globe", {
          yPercent: 12,
          ease: "none",
          scrollTrigger: {
            trigger: root.current,
            start: "top top",
            end: "bottom top",
            scrub: true,
          },
        });
      }

      return () => {
        window.removeEventListener("preloader:done", play);
        clearInterval(pollId);
        clearTimeout(failsafeId);
      };
    },
    { scope: root }
  );

  return (
    <section
      ref={root}
      className="relative flex min-h-[100svh] flex-col justify-end overflow-hidden"
      style={{
        background:
          "linear-gradient(180deg, #04050f 0%, #060920 26%, #101d7a 55%, #2437c4 74%, #6d7ce8 90%, #dde1f8 100%)",
      }}
    >
      {/* globe — upper right on desktop, upper area on mobile */}
      <div
        className="hero-globe absolute inset-x-0 top-0 h-[68vh] opacity-0 md:left-auto md:right-[-14vw] md:top-[-8vh] md:h-[108vh] md:w-[84vw]"
        style={{
          maskImage:
            "linear-gradient(180deg, #000 0%, #000 70%, transparent 98%)",
          WebkitMaskImage:
            "linear-gradient(180deg, #000 0%, #000 70%, transparent 98%)",
        }}
      >
        <Globe className="h-full w-full" />
      </div>

      <div className="relative mx-auto w-full max-w-[1440px] px-5 pb-16 pt-[62vh] md:px-10 md:pb-20 md:pt-40">
        <p className="hero-eyebrow mb-5 font-mono text-xs font-bold uppercase tracking-[0.26em] text-white opacity-0">
          One operator
        </p>

        <h1 className="display text-[15vw] uppercase leading-[0.95] text-white md:text-[8.2vw]">
          {LINES.map((line, li) => (
            <span key={li} className="block overflow-hidden pb-[0.06em]">
              {line.map((w) => (
                <span
                  key={w}
                  className="hero-word inline-block will-change-transform"
                >
                  {w}&nbsp;
                </span>
              ))}
            </span>
          ))}
        </h1>

        <div className="mt-8 flex flex-col gap-8 md:mt-12 md:flex-row md:items-end md:justify-between">
          <p className="hero-sub max-w-md text-base leading-relaxed text-white/85 opacity-0 md:text-lg">
            Freight forwarding, land transport and customs brokerage — unified
            under one accountable team, from first pickup to final delivery.
          </p>
          <div className="hero-cta flex gap-4 opacity-0">
            <Link href="#cta" className="btn btn-primary">
              Talk with us
            </Link>
            <Link
              href="#services"
              className="btn text-white shadow-[inset_0_0_0_1px_rgba(255,255,255,0.5)] hover:bg-white hover:text-black"
            >
              Our services
            </Link>
          </div>
        </div>
      </div>
    </section>
  );
}
