"use client";

import { useState } from "react";
import { AnimatePresence, motion } from "framer-motion";
import { Plus, Minus } from "lucide-react";
import { cn } from "@/lib/utils/cn";

export interface FAQItem {
  question: string;
  answer: string;
  category: string;
}

interface FAQAccordionProps {
  items: FAQItem[];
}

export function FAQAccordion({ items }: FAQAccordionProps) {
  const [openIdx, setOpenIdx] = useState<number | null>(null);
  const [activeCat, setActiveCat] = useState<string>("All");

  const categories = ["All", ...Array.from(new Set(items.map((i) => i.category)))];
  const filtered = activeCat === "All" ? items : items.filter((i) => i.category === activeCat);

  return (
    <div className="w-full">
      <div className="flex flex-wrap gap-2 mb-8">
        {categories.map((cat) => (
          <button
            key={cat}
            onClick={() => setActiveCat(cat)}
            className={cn(
              "px-4 py-2 rounded-full text-sm font-medium transition-colors border",
              activeCat === cat
                ? "bg-ocean-gradient text-white border-transparent"
                : "border-border text-text-secondary hover:border-aqua/50"
            )}
          >
            {cat}
          </button>
        ))}
      </div>
      <div className="space-y-3">
        {filtered.map((item, i) => (
          <div key={i} className="glass rounded-lg overflow-hidden">
            <button
              onClick={() => setOpenIdx(openIdx === i ? null : i)}
              className="w-full px-5 py-4 flex items-center justify-between text-left"
            >
              <span className="text-text-primary font-medium pr-4">{item.question}</span>
              {openIdx === i ? (
                <Minus className="w-5 h-5 text-aqua flex-shrink-0" />
              ) : (
                <Plus className="w-5 h-5 text-text-muted flex-shrink-0" />
              )}
            </button>
            <AnimatePresence>
              {openIdx === i && (
                <motion.div
                  initial={{ height: 0, opacity: 0 }}
                  animate={{ height: "auto", opacity: 1 }}
                  exit={{ height: 0, opacity: 0 }}
                  transition={{ duration: 0.2 }}
                  className="overflow-hidden"
                >
                  <p className="px-5 pb-4 text-text-secondary text-sm leading-relaxed">{item.answer}</p>
                </motion.div>
              )}
            </AnimatePresence>
          </div>
        ))}
      </div>
    </div>
  );
}
