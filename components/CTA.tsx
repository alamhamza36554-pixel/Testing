"use client";

import { useRef } from "react";
import Link from "next/link";
import { gsap, useGSAP } from "@/lib/gsap";
import { useHeadingReveal } from "@/lib/useHeadingReveal";

export default function CTA() {
  const root = useRef<HTMLElement>(null);
  useHeadingReveal(root);

  useGSAP(
    () => {
      if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
      gsap.fromTo(
        ".cta-body > *:not([data-split])",
        { y: 30, opacity: 0 },
        {
          y: 0,
          opacity: 1,
          duration: 1,
          ease: "power3.out",
          stagger: 0.15,
          scrollTrigger: { trigger: root.current, start: "top 70%", once: true },
        }
      );
    },
    { scope: root }
  );

  return (
    <section
      id="cta"
      ref={root}
      className="relative overflow-hidden border-t hairline"
    >
      <div className="glow glow-blue left-1/2 top-1/2 h-[70vh] w-[70vw] -translate-x-1/2 -translate-y-1/2" />
      <div className="glow glow-white left-[15%] top-[20%] h-[30vh] w-[30vw]" />

      <div className="cta-body relative mx-auto flex max-w-[1440px] flex-col items-center px-5 py-32 text-center md:px-10 md:py-44">
        <h2 data-split className="display max-w-4xl text-5xl uppercase md:text-8xl">
          Ready to move smarter?
        </h2>
        <p className="mt-8 max-w-md text-muted">
          Tell us where your freight needs to be — we&apos;ll handle every leg
          of getting it there.
        </p>
        <Link href="mailto:hello@oneleg.example" className="btn btn-primary mt-10">
          Work with us
        </Link>
      </div>
    </section>
  );
}
