import Link from "next/link";
import { FadeIn } from "@/components/animations/FadeIn";
import { BookOpen, Video, Award } from "lucide-react";

const sections = [
  { icon: BookOpen, title: "Beginner Guide", description: "New to model building? Start here with our comprehensive 6-step guide.", href: "/learn/beginner-guide", image: "https://images.unsplash.com/photo-1504917595217-d4dc5ebe6122?w=600&q=80" },
  { icon: Video, title: "Tutorials", description: "Step-by-step tutorials covering techniques from basic to advanced.", href: "/learn/tutorials", image: "https://images.unsplash.com/photo-1513519245088-0e12902e3566?w=600&q=80" },
  { icon: Award, title: "Showcase", description: "Get inspired by builds from our community of talented creators.", href: "/learn/showcase", image: "https://images.unsplash.com/photo-1593305841991-05c297ba4575?w=600&q=80" },
];

export default function LearnPage() {
  return (
    <div className="container-custom py-10">
      <FadeIn className="text-center mb-12">
        <p className="text-gold text-sm tracking-widest uppercase mb-2">Knowledge Base</p>
        <h1 className="font-display text-4xl md:text-5xl tracking-wider">LEARN</h1>
      </FadeIn>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {sections.map((s, i) => (
          <FadeIn key={s.title} delay={i * 0.1}>
            <Link href={s.href} className="group block bg-bg-secondary rounded-xl overflow-hidden hover-lift">
              <div className="relative h-48">
                {/* eslint-disable-next-line @next/next/no-img-element */}
                <img src={s.image} alt={s.title} className="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105" />
                <div className="absolute inset-0 bg-gradient-to-t from-bg-secondary to-transparent" />
                <div className="absolute bottom-3 left-3 w-10 h-10 rounded-full bg-gold-gradient flex items-center justify-center">
                  <s.icon className="w-5 h-5 text-white" />
                </div>
              </div>
              <div className="p-5">
                <h3 className="font-display text-xl tracking-wider mb-2">{s.title}</h3>
                <p className="text-text-muted text-sm">{s.description}</p>
              </div>
            </Link>
          </FadeIn>
        ))}
      </div>
    </div>
  );
}
