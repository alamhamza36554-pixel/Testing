/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  // Placeholder assets are pre-sized cutouts animated via transforms;
  // skip the optimizer so arbitrary intrinsic widths don't 400.
  images: {
    unoptimized: true,
  },
};

export default nextConfig;
