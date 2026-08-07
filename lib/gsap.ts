import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { useGSAP } from "@gsap/react";

if (typeof window !== "undefined") {
  gsap.registerPlugin(ScrollTrigger, useGSAP);
}

export { gsap, ScrollTrigger, useGSAP };

export const EASE = "power3.out";

/** Shared matchMedia breakpoint conditions for signature scenes. */
export const MM_CONDITIONS = {
  desktop: "(min-width: 768px) and (prefers-reduced-motion: no-preference)",
  mobile: "(max-width: 767px) and (prefers-reduced-motion: no-preference)",
  reduced: "(prefers-reduced-motion: reduce)",
};

/** Simple y+opacity staggered reveal for a set of elements. */
export function revealBatch(
  targets: gsap.DOMTarget,
  vars: gsap.TweenVars = {}
) {
  gsap.set(targets, { y: 40, opacity: 0 });
  ScrollTrigger.batch(targets as gsap.DOMTarget, {
    start: "top 88%",
    once: true,
    onEnter: (batch) =>
      gsap.to(batch, {
        y: 0,
        opacity: 1,
        duration: 1,
        ease: "power3.out",
        stagger: 0.12,
        overwrite: true,
        ...vars,
      }),
  });
}
