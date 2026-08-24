import { FadeIn } from "@/components/animations/FadeIn";
import { Clock, BarChart } from "lucide-react";

const tutorials = [
  { title: "Nub Removal Techniques", category: "Basics", level: "Beginner", time: "10 min", image: "https://images.unsplash.com/photo-1571903077046-a8c97e09b4a8?w=600&q=80" },
  { title: "Proper Sanding Methods", category: "Basics", level: "Beginner", time: "15 min", image: "https://images.unsplash.com/photo-1606293459337-0b8d8b9bfbe1?w=600&q=80" },
  { title: "Panel Line Basics", category: "Detailing", level: "Intermediate", time: "20 min", image: "https://images.unsplash.com/photo-1504917595217-d4dc5ebe6122?w=600&q=80" },
  { title: "Airbrush Fundamentals", category: "Painting", level: "Intermediate", time: "30 min", image: "https://images.unsplash.com/photo-1513519245088-0e12902e3566?w=600&q=80" },
  { title: "Water Slide Decals", category: "Detailing", level: "Intermediate", time: "25 min", image: "https://images.unsplash.com/photo-1503602642458-232111445657?w=600&q=80" },
  { title: "Weathering Effects", category: "Advanced", level: "Advanced", time: "45 min", image: "https://images.unsplash.com/photo-1556228453-efd6c1ff04f6?w=600&q=80" },
  { title: "Custom Color Mixing", category: "Painting", level: "Advanced", time: "40 min", image: "https://images.unsplash.com/photo-1509347528160-9a9e33742cdb?w=600&q=80" },
  { title: "LED Installation", category: "Advanced", level: "Advanced", time: "60 min", image: "https://images.unsplash.com/photo-1593305841991-05c297ba4575?w=600&q=80" },
];

export default function TutorialsPage() {
  return (
    <div className="container-custom py-10">
      <FadeIn className="text-center mb-12">
        <p className="text-gold text-sm tracking-widest uppercase mb-2">Step by Step</p>
        <h1 className="font-display text-4xl md:text-5xl tracking-wider">TUTORIALS</h1>
      </FadeIn>
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
        {tutorials.map((t, i) => (
          <FadeIn key={t.title} delay={i * 0.05}>
            <div className="bg-bg-secondary rounded-xl overflow-hidden hover-lift">
              <div className="relative h-40">
                {/* eslint-disable-next-line @next/next/no-img-element */}
                <img src={t.image} alt={t.title} className="w-full h-full object-cover" />
                <span className="absolute top-2 right-2 bg-bg-primary/80 text-gold text-xs px-2 py-1 rounded">{t.category}</span>
              </div>
              <div className="p-4">
                <h3 className="text-text-primary font-medium text-sm mb-2">{t.title}</h3>
                <div className="flex items-center gap-3 text-xs text-text-muted">
                  <span className="flex items-center gap-1"><BarChart className="w-3 h-3" /> {t.level}</span>
                  <span className="flex items-center gap-1"><Clock className="w-3 h-3" /> {t.time}</span>
                </div>
              </div>
            </div>
          </FadeIn>
        ))}
      </div>
    </div>
  );
}
