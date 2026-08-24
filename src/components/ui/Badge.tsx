"use client";

import { ReactNode } from "react";
import { cn } from "@/lib/utils/cn";

type Variant = "gold" | "success" | "danger" | "muted" | "outline";

interface BadgeProps {
  children: ReactNode;
  variant?: Variant;
  className?: string;
}

const variants: Record<Variant, string> = {
  gold: "bg-gold/15 text-gold border-gold/30",
  success: "bg-green-500/15 text-green-400 border-green-500/30",
  danger: "bg-red-500/15 text-red-400 border-red-500/30",
  muted: "bg-bg-hover text-text-muted border-border",
  outline: "border-border text-text-secondary",
};

export function Badge({ children, variant = "gold", className }: BadgeProps) {
  return (
    <span
      className={cn(
        "inline-flex items-center gap-1 px-2.5 py-0.5 text-xs font-medium rounded-full border",
        variants[variant],
        className
      )}
    >
      {children}
    </span>
  );
}
