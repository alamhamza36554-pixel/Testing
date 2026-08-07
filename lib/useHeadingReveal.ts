"use client";

import { RefObject } from "react";
import SplitType from "split-type";
import { gsap, useGSAP } from "@/lib/gsap";

/**
 * Splits every `[data-split]` element inside `scope` into masked lines and
 * reveals them on scroll. Falls back to a simple fade for reduced motion.
 */
export function useHeadingReveal(scope: RefObject<HTMLElement>) {
  useGSAP(
    () => {
      const el = scope.current;
      if (!el) return;

      const targets = gsap.utils.toArray<HTMLElement>("[data-split]", el);
      if (!targets.length) return;

      const reduced = window.matchMedia(
        "(prefers-reduced-motion: reduce)"
      ).matches;

      const splits: SplitType[] = [];

      targets.forEach((target) => {
        if (reduced) {
          gsap.fromTo(
            target,
            { opacity: 0 },
            {
              opacity: 1,
              duration: 0.8,
              scrollTrigger: { trigger: target, start: "top 88%", once: true },
            }
          );
          return;
        }

        const split = new SplitType(target, {
          types: "lines",
          lineClass: "split-line",
        });
        splits.push(split);

        split.lines?.forEach((line) => {
          const mask = document.createElement("div");
          mask.style.overflow = "hidden";
          line.parentNode?.insertBefore(mask, line);
          mask.appendChild(line);
        });

        gsap.fromTo(
          split.lines,
          { yPercent: 110 },
          {
            yPercent: 0,
            duration: 1.1,
            ease: "power4.out",
            stagger: 0.09,
            scrollTrigger: { trigger: target, start: "top 85%", once: true },
          }
        );
      });

      return () => splits.forEach((s) => s.revert());
    },
    { scope }
  );
}
