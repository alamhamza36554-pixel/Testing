const PATHS: Record<string, React.ReactNode> = {
  plane: (
    <path d="M2 16l9-2 3-9 2 1-1 8 6 2 1-3 2 1v5l-2 1-1-1-6 1-3 6-2-1 1-6-9 2z" />
  ),
  ship: (
    <path d="M3 18l2-7h3V7h8v4h3l2 7c-2 0-2 2-5 2s-3-2-5-2-2 2-5 2-3-2-3-2zm7-11h4v4h-4z" />
  ),
  stamp: (
    <path d="M9 3h6v6l2 2v3H7v-3l2-2zM5 17h14v4H5z" />
  ),
  warehouse: (
    <path d="M3 21V9l9-6 9 6v12h-4v-8H7v8zm6 0v-3h6v3zm0-5v-3h6v3z" />
  ),
  crane: (
    <path d="M4 21V9h3v12zM7 5l13 3v2h-3v4l-2 1-2-1V10H7z M2 21h8v-2H2z" />
  ),
  truck: (
    <path d="M2 6h12v10H2zm12 3h4l3 4v3h-7zM6 19a2 2 0 110-4 2 2 0 010 4zm11 0a2 2 0 110-4 2 2 0 010 4z" />
  ),
  contact: (
    <path d="M12 3a5 5 0 015 5c0 2.8-2.2 5-5 5s-5-2.2-5-5a5 5 0 015-5zm-8 18c0-4 3.6-6 8-6s8 2 8 6z" />
  ),
  eye: (
    <path d="M12 5C6 5 2 12 2 12s4 7 10 7 10-7 10-7-4-7-10-7zm0 10.5A3.5 3.5 0 1112 8.5a3.5 3.5 0 010 7z" />
  ),
  shield: (
    <path d="M12 2l8 3v6c0 5-3.4 9.4-8 11-4.6-1.6-8-6-8-11V5zm-1.2 13.2l6-6-1.4-1.4-4.6 4.6-2-2-1.4 1.4z" />
  ),
  tag: (
    <path d="M3 3h8l10 10-8 8L3 11zm5 6a2 2 0 100-4 2 2 0 000 4z" />
  ),
  bolt: <path d="M13 2L4 14h6l-1 8 9-12h-6z" />,
};

export default function ServiceIcon({ name }: { name: string }) {
  return (
    <div className="mb-6 inline-flex h-14 w-14 items-center justify-center rounded-2xl border hairline bg-gradient-to-br from-white/[0.08] to-transparent shadow-[inset_0_1px_0_rgba(255,255,255,0.15)]">
      <svg
        viewBox="0 0 24 24"
        className="h-6 w-6 fill-white/80"
        aria-hidden="true"
      >
        {PATHS[name] ?? PATHS.truck}
      </svg>
    </div>
  );
}
