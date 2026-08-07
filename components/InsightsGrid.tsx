"use client";

import { useRef } from "react";
import Image from "next/image";
import Link from "next/link";
import { revealBatch, useGSAP } from "@/lib/gsap";
import { useHeadingReveal } from "@/lib/useHeadingReveal";
import { ARTICLES } from "@/lib/data";

export function ArticleCard({ article }: { article: (typeof ARTICLES)[number] }) {
  return (
    <Link
      href="/insights"
      className="insight-card group block overflow-hidden rounded-2xl border hairline bg-white/[0.02] transition-colors duration-500 hover:border-accent/50"
    >
      <div className="relative aspect-[3/2] overflow-hidden">
        <Image
          src={article.image}
          alt=""
          fill
          sizes="(max-width: 768px) 100vw, 33vw"
          className="object-cover transition-transform duration-700 ease-out group-hover:scale-105"
        />
      </div>
      <div className="p-6">
        <div className="mb-3 flex items-center gap-3 text-xs">
          <span className="rounded-full border border-accent/40 px-3 py-1 text-accent">
            {article.category}
          </span>
          <span className="text-muted">{article.date}</span>
        </div>
        <h3 className="display text-lg leading-snug transition-colors group-hover:text-white">
          {article.title}
        </h3>
      </div>
    </Link>
  );
}

export default function InsightsGrid() {
  const root = useRef<HTMLElement>(null);
  useHeadingReveal(root);

  useGSAP(
    () => {
      if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
      revealBatch(".insight-card");
    },
    { scope: root }
  );

  return (
    <section ref={root} className="border-t hairline">
      <div className="mx-auto max-w-[1440px] px-5 py-24 md:px-10 md:py-36">
        <p className="eyebrow mb-4">Insights</p>
        <div className="mb-14 flex items-end justify-between gap-6 md:mb-20">
          <h2 data-split className="display max-w-3xl text-4xl uppercase md:text-6xl">
            What&apos;s moving in your industry
          </h2>
          <Link
            href="/insights"
            className="group hidden shrink-0 items-center gap-2 text-sm text-white/70 transition-colors hover:text-white md:inline-flex"
          >
            View all
            <span className="text-accent transition-transform duration-300 group-hover:translate-x-1.5">
              →
            </span>
          </Link>
        </div>

        <div className="grid grid-cols-1 gap-5 md:grid-cols-2 lg:grid-cols-3">
          {ARTICLES.map((a) => (
            <ArticleCard key={a.slug} article={a} />
          ))}
        </div>

        <Link
          href="/insights"
          className="btn btn-secondary mt-10 w-full md:hidden"
        >
          View all insights
        </Link>
      </div>
    </section>
  );
}
