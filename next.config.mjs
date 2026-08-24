/** @type {import('next').NextConfig} */
const nextConfig = {
  // The catalog is fully pre-rendered, so ship it as a small static site.
  // This avoids keeping a Node.js runtime on the production instance.
  output: "export",
  // Version the public asset prefix so a new deployment never reuses an
  // edge-cached JavaScript response from a previous build.
  assetPrefix: "/v2",
  images: {
    remotePatterns: [
      {
        protocol: "https",
        hostname: "**",
      },
    ],
    unoptimized: true,
  },
};

export default nextConfig;
