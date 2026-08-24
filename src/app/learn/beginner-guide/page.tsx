import Link from "next/link";
import { FadeIn } from "@/components/animations/FadeIn";

const steps = [
  { number: "01", title: "Gather Your Tools", description: "Start with the basics: a quality nipper, hobby knife, cutting mat, and sanding tools." },
  { number: "02", title: "Remove Parts Carefully", description: "Use your nipper to cut parts from the sprue, leaving a small nub. Then trim flush with a hobby knife." },
  { number: "03", title: "Sand and Clean", description: "Smooth all nub marks with sanding sticks. Start with coarse grit and work your way to fine." },
  { number: "04", title: "Prime Your Model", description: "Apply a thin, even coat of primer. This helps paint adhere and brings out surface details." },
  { number: "05", title: "Paint with Patience", description: "Thin your paints and apply multiple thin coats. Let each layer dry completely before the next." },
  { number: "06", title: "Display with Pride", description: "Apply a top coat for protection, then find the perfect display spot for your completed build." },
];

export default function BeginnerGuidePage() {
  return (
    <div className="container-custom py-10">
      <FadeIn className="text-center mb-12">
        <p className="text-gold text-sm tracking-widest uppercase mb-2">Start Here</p>
        <h1 className="font-display text-4xl md:text-5xl tracking-wider">BEGINNER GUIDE</h1>
      </FadeIn>
      <div className="max-w-3xl mx-auto space-y-6">
        {steps.map((s, i) => (
          <FadeIn key={s.number} delay={i * 0.1}>
            <div className="bg-bg-secondary rounded-xl p-6 flex gap-6">
              <div className="font-display text-4xl text-gold/40 flex-shrink-0">{s.number}</div>
              <div>
                <h3 className="font-display text-xl tracking-wider mb-2">{s.title}</h3>
                <p className="text-text-secondary text-sm">{s.description}</p>
              </div>
            </div>
          </FadeIn>
        ))}
      </div>
      <FadeIn className="text-center mt-10">
        <Link href="/bundles" className="inline-flex bg-gold-gradient text-white px-8 py-3 rounded-lg font-semibold">
          Get the Starter Kit
        </Link>
      </FadeIn>
    </div>
  );
}
