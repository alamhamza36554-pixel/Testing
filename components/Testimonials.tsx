"use client";

import { useRef } from "react";
import { revealBatch, useGSAP } from "@/lib/gsap";
import { useHeadingReveal } from "@/lib/useHeadingReveal";
import { TESTIMONIALS } from "@/lib/data";

function initials(name: string) {
  return name
    .split(" ")
    .map((n) => n[0])
    .join("");
}

export default function Testimonials() {
  const root = useRef<HTMLElement>(null);
  useHeadingReveal(root);

  useGSAP(
    () => {
      if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
      revealBatch(".testimonial-card");
    },
    { scope: root }
  );

  return (
    <section ref={root} className="border-t hairline">
      <div className="mx-auto max-w-[1440px] px-5 py-24 md:px-10 md:py-36">
        <p className="eyebrow mb-4">Testimonials</p>
        <h2 data-split className="display mb-14 max-w-3xl text-4xl uppercase md:mb-20 md:text-6xl">
          Trusted by businesses across APAC
        </h2>

        {/* horizontal snap carousel on mobile, grid on md+ */}
        <div className="-mx-5 flex snap-x snap-mandatory gap-5 overflow-x-auto px-5 pb-4 md:mx-0 md:grid md:grid-cols-3 md:overflow-visible md:px-0 md:pb-0">
          {TESTIMONIALS.map((t) => (
            <figure
              key={t.name}
              className="testimonial-card card flex min-w-[85%] snap-center flex-col justify-between xs:min-w-[78%] md:min-w-0"
            >
              <blockquote className="mb-8 leading-relaxed text-white/85">
                &ldquo;{t.quote}&rdquo;
              </blockquote>
              <figcaption className="flex items-center gap-4 border-t hairline pt-6">
                <span className="flex h-11 w-11 shrink-0 items-center justify-center rounded-full bg-accent/20 text-sm font-medium text-accent">
                  {initials(t.name)}
                </span>
                <div>
                  <p className="text-sm font-medium">{t.name}</p>
                  <p className="text-xs text-muted">
                    {t.role}, {t.company}
                  </p>
                </div>
              </figcaption>
            </figure>
          ))}
        </div>
      </div>
    </section>
  );
}
