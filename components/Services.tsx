"use client";

import { useRef } from "react";
import { revealBatch, useGSAP } from "@/lib/gsap";
import { useHeadingReveal } from "@/lib/useHeadingReveal";
import { SERVICES } from "@/lib/data";
import ServiceIcon from "@/components/ServiceIcon";

export default function Services() {
  const root = useRef<HTMLElement>(null);
  useHeadingReveal(root);

  useGSAP(
    () => {
      if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
      revealBatch(".service-card");
    },
    { scope: root }
  );

  return (
    <section
      id="services"
      ref={root}
      className="border-t hairline"
    >
      <div className="mx-auto max-w-[1440px] px-5 py-24 md:px-10 md:py-36">
        <p className="eyebrow mb-4">Services</p>
        <div className="mb-14 flex flex-col gap-6 md:mb-20 md:flex-row md:items-end md:justify-between">
          <h2 data-split className="display max-w-3xl text-4xl uppercase md:text-6xl">
            Everything your freight needs. Under one group.
          </h2>
          <p className="max-w-sm text-muted">
            Six capabilities, one accountable operator. Mix and match — or hand
            us the whole chain and stop juggling vendors.
          </p>
        </div>

        <div className="grid grid-cols-1 gap-5 md:grid-cols-2 lg:grid-cols-3">
          {SERVICES.map((s) => (
            <article key={s.title} className="service-card card">
              <ServiceIcon name={s.icon} />
              <h3 className="display mb-3 text-xl">{s.title}</h3>
              <p className="text-sm leading-relaxed text-muted">
                {s.description}
              </p>
            </article>
          ))}
        </div>
      </div>
    </section>
  );
}
