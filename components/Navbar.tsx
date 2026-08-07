"use client";

import { useRef, useState } from "react";
import Link from "next/link";
import { gsap, useGSAP } from "@/lib/gsap";

const LINKS = [
  { label: "About", href: "#intro" },
  { label: "Services", href: "#services" },
  { label: "Industries", href: "#why-us" },
  { label: "Insights", href: "/insights" },
  { label: "Careers", href: "#" },
  { label: "Contact", href: "#cta" },
];

export default function Navbar() {
  const [scrolled, setScrolled] = useState(false);
  const [open, setOpen] = useState(false);
  const overlay = useRef<HTMLDivElement>(null);

  useGSAP(() => {
    const onScroll = () => setScrolled(window.scrollY > 24);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => window.removeEventListener("scroll", onScroll);
  });

  useGSAP(
    () => {
      const el = overlay.current;
      if (!el) return;
      if (open) {
        document.documentElement.style.overflow = "hidden";
        gsap.fromTo(
          el,
          { clipPath: "inset(0% 0% 100% 0%)" },
          { clipPath: "inset(0% 0% 0% 0%)", duration: 0.7, ease: "power4.inOut" }
        );
        gsap.fromTo(
          ".menu-link",
          { y: 80, opacity: 0 },
          {
            y: 0,
            opacity: 1,
            duration: 0.8,
            ease: "power3.out",
            stagger: 0.07,
            delay: 0.25,
          }
        );
        gsap.fromTo(
          ".menu-foot",
          { opacity: 0 },
          { opacity: 1, duration: 0.6, delay: 0.6 }
        );
      } else {
        document.documentElement.style.overflow = "";
      }
    },
    { dependencies: [open], scope: overlay }
  );

  return (
    <>
      <header
        className={`fixed inset-x-0 top-0 z-[70] transition-all duration-500 md:top-9 ${
          scrolled && !open
            ? "border-b hairline bg-ink/60 backdrop-blur-xl"
            : "border-b border-transparent bg-transparent"
        }`}
      >
        <nav className="mx-auto flex h-16 max-w-[1440px] items-center justify-between px-5 md:px-10">
          <Link
            href="/"
            className="display relative z-[60] text-2xl font-bold lowercase tracking-tight text-white"
          >
            ol<span className="text-ember">.</span>
          </Link>

          <button
            onClick={() => setOpen(!open)}
            className="relative z-[60] flex items-center gap-3 py-2 font-mono text-xs font-bold uppercase tracking-[0.22em] text-white"
            aria-label="Toggle menu"
            aria-expanded={open}
          >
            <span className="flex items-center gap-1">
              {[0, 1, 2, 3].map((i) => (
                <span
                  key={i}
                  className={`h-1.5 w-1.5 rounded-full transition-all duration-300 ${
                    open ? "bg-ember" : "bg-white/70"
                  }`}
                  style={{ transitionDelay: `${i * 40}ms` }}
                />
              ))}
            </span>
            {open ? "Close" : "Menu"}
          </button>
        </nav>
      </header>

      {open && (
        <div
          ref={overlay}
          className="fixed inset-0 z-[55] flex flex-col justify-between bg-[#04050f] pb-10 pt-28"
        >
          <ul className="mx-auto flex w-full max-w-[1440px] flex-col gap-1 px-5 md:px-10">
            {LINKS.map((l, i) => (
              <li key={l.label} className="overflow-hidden">
                <Link
                  href={l.href}
                  onClick={() => setOpen(false)}
                  className="menu-link display group flex items-baseline gap-4 py-1 text-5xl uppercase text-white transition-colors hover:text-ember md:text-7xl"
                >
                  <span className="font-mono text-xs text-ember">
                    0{i + 1}
                  </span>
                  {l.label}
                </Link>
              </li>
            ))}
          </ul>
          <div className="menu-foot mx-auto flex w-full max-w-[1440px] items-center justify-between border-t hairline px-5 pt-6 font-mono text-xs uppercase tracking-[0.14em] text-muted md:px-10">
            <a href="mailto:hello@oneleg.example" className="hover:text-white">
              hello@oneleg.example
            </a>
            <a href="#" className="hover:text-white">
              LinkedIn ↗
            </a>
          </div>
        </div>
      )}
    </>
  );
}
