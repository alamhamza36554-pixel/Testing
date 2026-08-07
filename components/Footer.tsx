import Image from "next/image";
import Link from "next/link";
import { COMPANY_LINKS, INDUSTRY_LINKS, SERVICE_LINKS } from "@/lib/data";

function LinkColumn({ title, links }: { title: string; links: string[] }) {
  return (
    <div>
      <p className="eyebrow mb-6">{title}</p>
      <ul className="space-y-2.5">
        {links.map((l) => (
          <li key={l}>
            <Link
              href="#"
              className="text-sm text-white/60 transition-colors hover:text-white"
            >
              {l}
            </Link>
          </li>
        ))}
      </ul>
    </div>
  );
}

const LEGAL = [
  "Privacy",
  "Terms",
  "QHSE",
  "Payment Policy",
  "Refund Policy",
];

export default function Footer() {
  return (
    <footer className="relative overflow-hidden border-t hairline">
      <Image
        src="/assets/world-map-dots.png"
        alt=""
        width={1400}
        height={700}
        className="pointer-events-none absolute bottom-0 right-[-10%] w-[70vw] opacity-[0.14]"
      />

      <div className="relative mx-auto max-w-[1440px] px-5 pb-10 pt-24 md:px-10 md:pt-32">
        <div className="grid gap-14 lg:grid-cols-[1.4fr_1fr_1fr_1fr]">
          <div>
            <p className="display max-w-xs text-3xl uppercase leading-tight md:text-4xl">
              One operator. Every leg of the journey.
            </p>
            <p className="mt-10 text-sm text-muted">
              ONELEG<span className="text-accent">.</span> Logistics Group
            </p>
          </div>

          <LinkColumn title="Company" links={COMPANY_LINKS} />
          <LinkColumn title="Industries" links={INDUSTRY_LINKS} />
          <LinkColumn title="Services" links={SERVICE_LINKS} />
        </div>

        <div className="mt-20 grid gap-10 border-t hairline pt-10 md:grid-cols-3">
          <div>
            <p className="eyebrow mb-4">Head office</p>
            <p className="text-sm leading-relaxed text-white/70">
              Level 12, 200 Harbour Esplanade
              <br />
              Docklands VIC 3008, Australia
            </p>
            <a
              href="https://maps.google.com"
              target="_blank"
              rel="noopener noreferrer"
              className="mt-3 inline-block text-sm text-accent hover:underline"
            >
              Direction on Google ↗
            </a>
          </div>

          <div>
            <p className="eyebrow mb-4">Operating across</p>
            <p className="text-sm leading-relaxed text-white/70">
              {["Australia", "New Zealand", "Hong Kong", "China"].map(
                (c, i) => (
                  <span key={c}>
                    <Link href="#" className="hover:text-white">
                      {c}
                    </Link>
                    {i < 3 && <span className="mx-2 text-white/25">/</span>}
                  </span>
                )
              )}
            </p>
          </div>

          <div>
            <p className="eyebrow mb-4">Contact</p>
            <p className="space-y-1 text-sm leading-relaxed text-white/70">
              <a
                href="mailto:hello@oneleg.example"
                className="block hover:text-white"
              >
                hello@oneleg.example
              </a>
              <a href="tel:+61130000000" className="block hover:text-white">
                Hotline: 1300 000 000
              </a>
              <span className="block">Mon–Fri, 8:00–18:00 AEST</span>
            </p>
          </div>
        </div>

        <div className="mt-16 flex flex-col gap-4 border-t hairline pt-6 text-xs text-muted md:flex-row md:items-center md:justify-between">
          <p>© {new Date().getFullYear()} Oneleg Logistics Group. All rights reserved.</p>
          <div className="flex flex-wrap items-center gap-x-5 gap-y-2">
            {LEGAL.map((l) => (
              <Link key={l} href="#" className="hover:text-white">
                {l}
              </Link>
            ))}
            <button className="hover:text-white">Cookie Settings</button>
          </div>
        </div>
      </div>
    </footer>
  );
}
