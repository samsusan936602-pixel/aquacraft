"use client";

import { FadeIn } from "@/components/animations/FadeIn";
import { Microscope, Leaf, Waves, Sparkles } from "lucide-react";

const steps = [
  { number: "01", icon: Microscope, title: "Select Tools", description: "Choose premium stainless steel tools designed for precision aquascaping." },
  { number: "02", icon: Leaf, title: "Gather Hardscape", description: "Pick natural stones and wood to build your underwater landscape foundation." },
  { number: "03", icon: Waves, title: "Plant & Design", description: "Plant with confidence using ergonomic tweezers and create your aquascape." },
  { number: "04", icon: Sparkles, title: "Maintain & Enjoy", description: "Keep your creation pristine with our cleaning and feeding accessories." },
];

export function ProcessSection() {
  return (
    <section className="py-20">
      <div className="container-custom">
        <FadeIn className="text-center mb-12">
          <p className="text-aqua text-sm tracking-widest uppercase mb-2">The Process</p>
          <h2 className="font-display text-4xl md:text-5xl text-ocean">Create in Four Steps</h2>
        </FadeIn>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          {steps.map((step, i) => (
            <FadeIn key={step.number} delay={i * 0.1}>
              <div className="relative bg-white rounded-xl p-6 hover-lift border border-border">
                <div className="absolute top-3 right-3 font-display text-3xl text-aqua/30">{step.number}</div>
                <div className="absolute bottom-3 left-3 w-10 h-10 rounded-full bg-ocean-gradient flex items-center justify-center">
                  <step.icon className="w-5 h-5 text-white" />
                </div>
                <div className="pt-2 pb-14">
                  <h3 className="font-display text-xl text-ocean mb-2">{step.title}</h3>
                  <p className="text-text-secondary text-sm">{step.description}</p>
                </div>
              </div>
            </FadeIn>
          ))}
        </div>
      </div>
    </section>
  );
}
