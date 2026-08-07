import Link from "next/link";
import { ARTICLES } from "@/lib/data";

export default function TopBar() {
  const latest = ARTICLES.slice(0, 3);
  // ticker items duplicated for a seamless loop
  const items = [...latest, ...latest];

  return (
    <div className="fixed inset-x-0 top-0 z-40 hidden h-9 items-center border-b hairline bg-ink/80 text-xs text-muted backdrop-blur-md md:flex">
      <div className="flex h-full shrink-0 items-center border-r hairline px-5">
        <span className="eyebrow text-[10px] text-white/70">News</span>
      </div>

      <div
        className="relative h-full flex-1 overflow-hidden"
        style={{ maskImage: "linear-gradient(90deg, transparent, #000 4%, #000 96%, transparent)" }}
      >
        <div
          className="marquee-track h-full items-center"
          style={{ "--marquee-duration": "45s" } as React.CSSProperties}
        >
          {items.map((a, i) => (
            <Link
              key={`${a.slug}-${i}`}
              href="/insights"
              className="flex items-center gap-3 whitespace-nowrap px-8 transition-colors hover:text-white"
            >
              <span className="h-1 w-1 rounded-full bg-accent" />
              {a.title}
            </Link>
          ))}
        </div>
      </div>

      <div className="flex h-full shrink-0 items-center gap-5 border-l hairline px-5">
        <Link href="#" className="transition-colors hover:text-white">
          Carbon Calculator
        </Link>
        <span className="text-white/20">|</span>
        <Link href="#" className="transition-colors hover:text-white">
          Live Tracking Portal
        </Link>
      </div>
    </div>
  );
}
