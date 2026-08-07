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
          { y: 60, opacity: 0 },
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
        className={`fixed inset-x-0 top-0 z-50 transition-all duration-500 md:top-9 ${
          scrolled
            ? "border-b hairline bg-ink/70 backdrop-blur-xl"
            : "border-b border-transparent bg-transparent"
        }`}
      >
        <nav className="mx-auto flex h-16 max-w-[1440px] items-center justify-between px-5 md:px-10">
          <Link href="/" className="display text-lg tracking-tight">
            ONELEG<span className="text-accent">.</span>
          </Link>

          <ul className="hidden items-center gap-8 lg:flex">
            {LINKS.map((l) => (
              <li key={l.label}>
                <Link
                  href={l.href}
                  className="text-sm text-white/70 transition-colors duration-300 hover:text-white"
                >
                  {l.label}
                </Link>
              </li>
            ))}
          </ul>

          <div className="flex items-center gap-4">
            <Link href="#cta" className="btn btn-primary hidden !py-2.5 lg:inline-flex">
              Work with us
            </Link>
            <button
              onClick={() => setOpen(!open)}
              className="flex h-10 w-10 flex-col items-center justify-center gap-1.5 lg:hidden"
              aria-label="Toggle menu"
              aria-expanded={open}
            >
              <span
                className={`h-px w-6 bg-white transition-transform duration-300 ${open ? "translate-y-[3.5px] rotate-45" : ""}`}
              />
              <span
                className={`h-px w-6 bg-white transition-transform duration-300 ${open ? "-translate-y-[3.5px] -rotate-45" : ""}`}
              />
            </button>
          </div>
        </nav>
      </header>

      {open && (
        <div
          ref={overlay}
          className="fixed inset-0 z-[45] flex flex-col justify-between bg-ink pb-10 pt-28 lg:hidden"
        >
          <ul className="flex flex-col gap-2 px-6">
            {LINKS.map((l, i) => (
              <li key={l.label} className="overflow-hidden">
                <Link
                  href={l.href}
                  onClick={() => setOpen(false)}
                  className="menu-link display block py-1 text-4xl uppercase"
                >
                  <span className="mr-3 text-sm text-accent">
                    0{i + 1}
                  </span>
                  {l.label}
                </Link>
              </li>
            ))}
          </ul>
          <div className="menu-foot flex items-center justify-between border-t hairline px-6 pt-6 text-sm text-muted">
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
