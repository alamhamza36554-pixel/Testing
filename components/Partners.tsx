"use client";

import { useRef } from "react";
import Image from "next/image";
import { useHeadingReveal } from "@/lib/useHeadingReveal";

function LogoRow({
  label,
  logos,
  duration,
}: {
  label: string;
  logos: string[];
  duration: string;
}) {
  const items = [...logos, ...logos];
  return (
    <div className="border-t hairline py-10">
      <p className="eyebrow mb-8">{label}</p>
      <div
        className="overflow-hidden"
        style={{
          maskImage:
            "linear-gradient(90deg, transparent, #000 8%, #000 92%, transparent)",
        }}
      >
        <div
          className="marquee-track items-center gap-6"
          style={{ "--marquee-duration": duration } as React.CSSProperties}
        >
          {items.map((name, i) => (
            <div
              key={`${name}-${i}`}
              className="flex h-16 w-44 shrink-0 items-center justify-center rounded-xl border hairline bg-white/[0.04] px-4 text-center text-xs text-white/40 grayscale transition-all duration-300 hover:bg-white/[0.08] hover:text-white hover:grayscale-0"
            >
              {name}
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

export default function Partners() {
  const root = useRef<HTMLElement>(null);
  useHeadingReveal(root);

  return (
    <section ref={root} className="relative overflow-hidden border-t hairline">
      <Image
        src="/assets/partners-bg.jpg"
        alt=""
        fill
        sizes="100vw"
        className="object-cover opacity-25"
      />
      <div className="absolute inset-0 bg-gradient-to-b from-ink via-ink/70 to-ink" />

      <div className="relative mx-auto max-w-[1440px] px-5 py-24 md:px-10 md:py-32">
        <h2 data-split className="display mb-14 max-w-2xl text-3xl uppercase md:text-5xl">
          The networks behind the network
        </h2>
        <LogoRow
          label="Our partners — airlines"
          logos={[
            "Qantas Freight",
            "Cathay Cargo",
            "Singapore Airlines",
            "Emirates SkyCargo",
            "ANA Cargo",
            "Korean Air Cargo",
            "Lufthansa Cargo",
            "United Cargo",
          ]}
          duration="38s"
        />
        <LogoRow
          label="Our partners — shipping lines"
          logos={[
            "Maersk",
            "MSC",
            "CMA CGM",
            "COSCO Shipping",
            "Hapag-Lloyd",
            "ONE",
            "Evergreen",
            "Yang Ming",
          ]}
          duration="46s"
        />
      </div>
    </section>
  );
}
