"use client";

import { useState } from "react";
import { ARTICLES } from "@/lib/data";
import { ArticleCard } from "@/components/InsightsGrid";

const CATEGORIES = [
  "All",
  "Featured",
  "Company News",
  "Industry News",
  "Case Studies",
] as const;

export default function InsightsIndex() {
  const [active, setActive] = useState<(typeof CATEGORIES)[number]>("All");

  const filtered =
    active === "All"
      ? ARTICLES
      : ARTICLES.filter((a) => a.category === active);

  return (
    <div className="grid gap-12 lg:grid-cols-[220px_1fr]">
      <aside>
        <p className="eyebrow mb-6">Categories</p>
        <ul className="flex flex-wrap gap-2 lg:flex-col lg:gap-0 lg:space-y-1">
          {CATEGORIES.map((c) => {
            const count =
              c === "All"
                ? ARTICLES.length
                : ARTICLES.filter((a) => a.category === c).length;
            return (
              <li key={c}>
                <button
                  onClick={() => setActive(c)}
                  className={`flex items-center gap-2 rounded-full border px-4 py-2 text-sm transition-all duration-300 lg:w-full lg:justify-between lg:rounded-lg ${
                    active === c
                      ? "border-accent/60 bg-accent/10 text-white"
                      : "border-transparent text-muted hover:text-white"
                  }`}
                >
                  {c}
                  <span className="text-xs text-muted">{count}</span>
                </button>
              </li>
            );
          })}
        </ul>
      </aside>

      <div className="grid grid-cols-1 gap-5 md:grid-cols-2 xl:grid-cols-3">
        {filtered.map((a) => (
          <ArticleCard key={a.slug} article={a} />
        ))}
        {filtered.length === 0 && (
          <p className="text-muted">No articles in this category yet.</p>
        )}
      </div>
    </div>
  );
}
