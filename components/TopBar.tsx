import Link from "next/link";

export default function TopBar() {
  return (
    <div className="fixed inset-x-0 top-0 z-40 hidden h-9 items-center justify-between border-b border-white/10 bg-[#04050f]/80 px-5 font-mono text-[10px] font-bold uppercase tracking-[0.22em] text-white/60 backdrop-blur-md md:flex md:px-10">
      <Link href="#" className="transition-colors hover:text-white">
        Carbon Calculator
      </Link>
      <span className="text-white/20">|</span>
      <Link href="#" className="transition-colors hover:text-white">
        Live Tracking Portal
      </Link>
    </div>
  );
}
