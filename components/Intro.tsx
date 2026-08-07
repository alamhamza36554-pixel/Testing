"use client";

import { useRef } from "react";
import Image from "next/image";
import Link from "next/link";
import { gsap, useGSAP } from "@/lib/gsap";

export default function Intro() {
  const root = useRef<HTMLElement>(null);

  useGSAP(
    () => {
      const reduced = window.matchMedia(
        "(prefers-reduced-motion: reduce)"
      ).matches;

      if (reduced) {
        gsap.set([".intro-img", ".intro-copy > *"], {
          opacity: 1,
          clipPath: "none",
        });
        return;
      }

      gsap.fromTo(
        ".intro-img",
        { scale: 0.9, clipPath: "inset(12% 12% 12% 12% round 24px)" },
        {
          scale: 1,
          clipPath: "inset(0% 0% 0% 0% round 24px)",
          duration: 1.4,
          ease: "power3.out",
          scrollTrigger: { trigger: ".intro-img", start: "top 80%", once: true },
        }
      );

      gsap.fromTo(
        ".intro-copy > *",
        { y: 40, opacity: 0 },
        {
          y: 0,
          opacity: 1,
          duration: 1,
          ease: "power3.out",
          stagger: 0.12,
          scrollTrigger: { trigger: ".intro-copy", start: "top 80%", once: true },
        }
      );
    },
    { scope: root }
  );

  return (
    <section id="intro" ref={root} className="bg-lavender text-[#0b0d1c]">
      <div className="mx-auto grid max-w-[1440px] items-center gap-12 px-5 py-24 md:grid-cols-2 md:gap-16 md:px-10 md:py-36">
        <div className="intro-img relative aspect-[4/3] overflow-hidden rounded-3xl will-change-transform">
          <Image
            src="/assets/highway.jpg"
            alt="Freight moving along a highway at dusk"
            fill
            sizes="(max-width: 768px) 100vw, 50vw"
            className="object-cover"
          />
        </div>

        <div className="intro-copy">
          <p className="mb-5 font-mono text-[11px] font-bold uppercase tracking-[0.22em] text-[#0b0d1c]/60">
            Who we are
          </p>
          <h2 className="display mb-8 text-4xl uppercase md:text-6xl">
            We move freight. We own the outcome.
          </h2>
          <p className="mb-5 leading-relaxed text-[#0b0d1c]/70">
            Most logistics problems aren&apos;t transport problems —
            they&apos;re accountability problems. When your forwarder, carrier
            and broker are three different companies, every delay becomes
            someone else&apos;s fault.
          </p>
          <p className="mb-8 leading-relaxed text-[#0b0d1c]/70">
            We built one group that runs every leg: international freight,
            domestic transport and in-house customs brokerage. One contract,
            one point of contact, one team that answers for the result.
          </p>
          <Link
            href="#services"
            className="group inline-flex items-center gap-2 font-mono text-xs font-bold uppercase tracking-[0.16em]"
          >
            Learn more
            <span className="text-ember transition-transform duration-300 group-hover:translate-x-1.5">
              →
            </span>
          </Link>
        </div>
      </div>
    </section>
  );
}
