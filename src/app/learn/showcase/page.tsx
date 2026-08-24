import { FadeIn } from "@/components/animations/FadeIn";
import { Heart, Eye } from "lucide-react";

const showcases = [
  { title: "RX-78 Custom Build", builder: "BuildMaster2024", likes: 342, views: 1200, image: "https://images.unsplash.com/photo-1571903077046-a8c97e09b4a8?w=600&q=80" },
  { title: "Diorama: Snow Base", builder: "ScenicPro", likes: 287, views: 980, image: "https://images.unsplash.com/photo-1503602642458-232111445657?w=600&q=80" },
  { title: "Mecha Weathering", builder: "IronPainter", likes: 456, views: 2100, image: "https://images.unsplash.com/photo-1556228453-efd6c1ff04f6?w=600&q=80" },
  { title: "1/144 Scale Diorama", builder: "MiniWorld", likes: 198, views: 750, image: "https://images.unsplash.com/photo-1593305841991-05c297ba4575?w=600&q=80" },
  { title: "LED Custom Kit", builder: "GlowForge", likes: 521, views: 2400, image: "https://images.unsplash.com/photo-1509347528160-9a9e33742cdb?w=600&q=80" },
  { title: "Classic Finish", builder: "OldSchoolBuilder", likes: 234, views: 890, image: "https://images.unsplash.com/photo-1513519245088-0e12902e3566?w=600&q=80" },
];

export default function ShowcasePage() {
  return (
    <div className="container-custom py-10">
      <FadeIn className="text-center mb-12">
        <p className="text-gold text-sm tracking-widest uppercase mb-2">Community</p>
        <h1 className="font-display text-4xl md:text-5xl tracking-wider">SHOWCASE</h1>
      </FadeIn>
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
        {showcases.map((s, i) => (
          <FadeIn key={s.title} delay={i * 0.1}>
            <div className="bg-bg-secondary rounded-xl overflow-hidden hover-lift">
              <div className="relative h-56">
                {/* eslint-disable-next-line @next/next/no-img-element */}
                <img src={s.image} alt={s.title} className="w-full h-full object-cover" />
                <div className="absolute inset-0 bg-gradient-to-t from-bg-secondary to-transparent" />
              </div>
              <div className="p-5">
                <h3 className="text-text-primary font-medium mb-1">{s.title}</h3>
                <p className="text-gold text-sm mb-3">by {s.builder}</p>
                <div className="flex items-center gap-4 text-sm text-text-muted">
                  <span className="flex items-center gap-1"><Heart className="w-4 h-4" /> {s.likes}</span>
                  <span className="flex items-center gap-1"><Eye className="w-4 h-4" /> {s.views}</span>
                </div>
              </div>
            </div>
          </FadeIn>
        ))}
      </div>
    </div>
  );
}
