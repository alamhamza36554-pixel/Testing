"use client";

import { useRef } from "react";
import Link from "next/link";
import { gsap, useGSAP } from "@/lib/gsap";

const LINE_1 = ["Every", "leg", "of"];
const LINE_2 = ["the", "journey"];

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
      const star = q(".hero-star");

      let played = false;
      const play = () => {
        if (played) return;
        played = true;
        if (reduced) {
          gsap.set([...words, ...eyebrow, ...sub, ...cta], {
            y: 0,
            opacity: 1,
          });
          return;
        }
        const tl = gsap.timeline({ defaults: { ease: "power4.out" } });
        tl.fromTo(eyebrow, { y: 20, opacity: 0 }, { y: 0, opacity: 1, duration: 0.8 })
          .fromTo(
            words,
            { yPercent: 110 },
            { yPercent: 0, duration: 1.2, stagger: 0.09 },
            0.1
          )
          .fromTo(
            [...sub, ...cta],
            { y: 30, opacity: 0 },
            { y: 0, opacity: 1, duration: 1, stagger: 0.12 },
            0.7
          )
          .fromTo(
            star,
            { scale: 0, rotate: -90 },
            { scale: 1, rotate: 0, duration: 1.2, ease: "back.out(1.6)" },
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
        // subtle parallax on background glow layers
        gsap.to(".hero-glow-1", {
          yPercent: 30,
          ease: "none",
          scrollTrigger: {
            trigger: root.current,
            start: "top top",
            end: "bottom top",
            scrub: true,
          },
        });
        gsap.to(".hero-glow-2", {
          yPercent: -25,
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
      className="relative flex min-h-[100svh] flex-col justify-center overflow-hidden px-5 pt-28 md:px-10"
    >
      {/* background glows */}
      <div className="hero-glow-1 glow glow-blue left-[-15%] top-[5%] h-[60vh] w-[60vh]" />
      <div className="hero-glow-2 glow glow-white right-[-10%] top-[30%] h-[55vh] w-[55vh]" />
      <div className="hero-glow-1 glow glow-blue bottom-[-20%] left-[35%] h-[50vh] w-[70vh] opacity-60" />

      <div className="relative mx-auto w-full max-w-[1440px]">
        <p className="hero-eyebrow eyebrow mb-6 opacity-0">One operator</p>

        <h1 className="display text-[13.5vw] uppercase leading-[0.95] md:text-[9.5vw]">
          <span className="block overflow-hidden pb-[0.08em]">
            {LINE_1.map((w) => (
              <span key={w} className="hero-word inline-block will-change-transform">
                {w}&nbsp;
              </span>
            ))}
          </span>
          <span className="block overflow-hidden pb-[0.08em]">
            {LINE_2.map((w) => (
              <span key={w} className="hero-word inline-block will-change-transform">
                {w}&nbsp;
              </span>
            ))}
            <span className="hero-star ml-2 inline-block align-top text-[0.35em] text-accent">
              ✦
            </span>
          </span>
        </h1>

        <div className="mt-10 flex flex-col gap-8 md:mt-14 md:flex-row md:items-end md:justify-between">
          <p className="hero-sub max-w-md text-base leading-relaxed text-muted opacity-0 md:text-lg">
            Freight forwarding, land transport and customs brokerage — unified
            under one accountable team, from first pickup to final delivery.
          </p>
          <div className="hero-cta flex gap-4 opacity-0">
            <Link href="#cta" className="btn btn-primary">
              Talk with us
            </Link>
            <Link href="#services" className="btn btn-secondary">
              Our services
            </Link>
          </div>
        </div>
      </div>

      <div className="absolute bottom-0 left-0 right-0 border-t hairline" />
    </section>
  );
}
