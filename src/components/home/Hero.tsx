"use client";

import Link from "next/link";
import { motion } from "framer-motion";
import { ArrowRight, ChevronDown } from "lucide-react";

export function Hero() {
  return (
    <section className="relative min-h-[80vh] flex items-center justify-center overflow-hidden">
      {/* eslint-disable-next-line @next/next/no-img-element */}
      <img
        src="https://images.unsplash.com/photo-1522069169874-c58ec4b76be5?w=1920&q=80"
        alt="Beautiful aquascaped aquarium"
        className="absolute inset-0 w-full h-full object-cover"
      />
      <div className="absolute inset-0 bg-black/30" />

      <div className="relative z-10 container-custom text-center">
        <motion.p
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5 }}
          className="text-aqua text-sm tracking-widest uppercase mb-4"
        >
          Aquascaping &amp; Aquarium Lifestyle
        </motion.p>
        <motion.h1
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.1 }}
          className="font-display text-4xl md:text-6xl lg:text-7xl mb-6 leading-tight text-ocean"
        >
          Bring Nature
          <br />
          <span className="text-aqua">Into Your Space</span>
        </motion.h1>
        <motion.p
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5, delay: 0.3 }}
          className="text-text-secondary text-lg max-w-2xl mx-auto mb-8"
        >
          Premium aquascaping tools, hardscape materials, and aquarium accessories for creators who demand the best.
        </motion.p>
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5, delay: 0.4 }}
          className="flex flex-col sm:flex-row gap-4 justify-center"
        >
          <Link
            href="/shop"
            className="bg-ocean-gradient text-white px-8 py-3.5 rounded-lg font-semibold hover:opacity-90 transition-opacity inline-flex items-center gap-2"
          >
            Shop Collection <ArrowRight className="w-4 h-4" />
          </Link>
          <Link
            href="/learn"
            className="border border-border text-ocean px-8 py-3.5 rounded-lg font-semibold hover:border-aqua hover:bg-aqua/5 transition-colors"
          >
            Learn More
          </Link>
        </motion.div>

        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ duration: 0.5, delay: 0.6 }}
          className="flex items-center justify-center gap-8 mt-12"
        >
          <div className="text-center">
            <div className="font-display text-3xl text-aqua">140+</div>
            <div className="text-text-muted text-sm">Products</div>
          </div>
          <div className="w-px h-10 bg-border" />
          <div className="text-center">
            <div className="font-display text-3xl text-aqua">5</div>
            <div className="text-text-muted text-sm">Categories</div>
          </div>
          <div className="w-px h-10 bg-border" />
          <div className="text-center">
            <div className="font-display text-3xl text-aqua">7-Day</div>
            <div className="text-text-muted text-sm">Returns</div>
          </div>
        </motion.div>
      </div>
    </section>
  );
}
