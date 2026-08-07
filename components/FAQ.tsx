"use client";

import { useRef, useState } from "react";
import { revealBatch, useGSAP } from "@/lib/gsap";
import { useHeadingReveal } from "@/lib/useHeadingReveal";
import { FAQS } from "@/lib/data";

export default function FAQ() {
  const root = useRef<HTMLElement>(null);
  const [openIndex, setOpenIndex] = useState<number | null>(0);
  useHeadingReveal(root);

  useGSAP(
    () => {
      if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
      revealBatch(".faq-item", { y: 24 });
    },
    { scope: root }
  );

  return (
    <section ref={root} className="border-t hairline">
      <div className="mx-auto grid max-w-[1440px] gap-12 px-5 py-24 md:grid-cols-[1fr_1.6fr] md:px-10 md:py-36">
        <div>
          <h2 data-split className="display mb-6 text-5xl uppercase md:text-7xl">
            F.A.Q
          </h2>
          <p className="max-w-xs leading-relaxed text-muted">
            The questions every importer and exporter asks us — answered
            straight, without the freight jargon.
          </p>

          <div className="mt-12 hidden rounded-2xl border hairline p-8 md:block">
            <p className="display mb-2 text-lg">Still have questions?</p>
            <p className="mb-6 text-sm text-muted">
              A freight operator — not a bot — will get back to you within one
              business day.
            </p>
            <a href="mailto:hello@oneleg.example" className="btn btn-primary">
              Email us
            </a>
          </div>
        </div>

        <div>
          {FAQS.map((f, i) => {
            const open = openIndex === i;
            return (
              <div
                key={f.q}
                className="faq-item border-b hairline"
                data-open={open}
              >
                <button
                  onClick={() => setOpenIndex(open ? null : i)}
                  className="flex w-full items-center justify-between gap-6 py-6 text-left"
                  aria-expanded={open}
                >
                  <span className="display text-base md:text-lg">{f.q}</span>
                  <span className="faq-icon relative h-4 w-4 shrink-0">
                    <span className="absolute left-0 top-1/2 h-px w-full -translate-y-1/2 bg-white" />
                    <span className="absolute left-1/2 top-0 h-full w-px -translate-x-1/2 bg-white" />
                  </span>
                </button>
                <div className="faq-answer">
                  <div>
                    <p className="max-w-2xl pb-6 text-sm leading-relaxed text-muted">
                      {f.a}
                    </p>
                  </div>
                </div>
              </div>
            );
          })}

          <div className="mt-10 rounded-2xl border hairline p-8 md:hidden">
            <p className="display mb-2 text-lg">Still have questions?</p>
            <p className="mb-6 text-sm text-muted">
              A freight operator — not a bot — will get back to you within one
              business day.
            </p>
            <a href="mailto:hello@oneleg.example" className="btn btn-primary">
              Email us
            </a>
          </div>
        </div>
      </div>
    </section>
  );
}
