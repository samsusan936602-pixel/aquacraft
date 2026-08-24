import { FadeIn } from "@/components/animations/FadeIn";

export default function AboutPage() {
  return (
    <div className="container-custom py-20">
      <FadeIn className="text-center mb-16">
        <p className="text-aqua text-sm tracking-widest uppercase mb-2">Our Story</p>
        <h1 className="font-display text-4xl md:text-6xl text-ocean">About AquaCraft</h1>
      </FadeIn>

      <FadeIn className="max-w-3xl mx-auto mb-16">
        <p className="text-text-secondary text-lg leading-relaxed mb-6">
          AquaCraft was born in Colorado, USA, from a simple belief: everyone deserves to bring a piece of nature into their space. 
          We are not just another pet supplies store — we are a lifestyle brand for aquascapers, reef keepers, and aquarium enthusiasts 
          who see their tanks as living art.
        </p>
        <p className="text-text-secondary text-lg leading-relaxed">
          Inspired by the Japanese ADA Nature Aquarium philosophy and the Western minimalist tradition, 
          we curate premium tools, natural hardscape materials, and essential accessories that help you 
          create underwater worlds that inspire.
        </p>
      </FadeIn>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-8 mb-16">
        <FadeIn>
          <div className="bg-white rounded-xl p-8 border border-border">
            <h3 className="font-display text-2xl text-ocean mb-3">Our Mission</h3>
            <p className="text-text-secondary text-sm leading-relaxed">
              To provide aquascapers with premium tools and materials that make creating and maintaining 
              beautiful underwater landscapes accessible, enjoyable, and sustainable.
            </p>
          </div>
        </FadeIn>
        <FadeIn delay={0.1}>
          <div className="bg-white rounded-xl p-8 border border-border">
            <h3 className="font-display text-2xl text-ocean mb-3">Colorado Roots</h3>
            <p className="text-text-secondary text-sm leading-relaxed">
              Based in Colorado, USA, we ship nationwide. Our products are sourced from trusted 
              suppliers and backed by our 7-day return policy and commitment to customer satisfaction.
            </p>
          </div>
        </FadeIn>
        <FadeIn delay={0.2}>
          <div className="bg-white rounded-xl p-8 border border-border">
            <h3 className="font-display text-2xl text-ocean mb-3">Creator First</h3>
            <p className="text-text-secondary text-sm leading-relaxed">
              Every product is chosen by aquascapers, for aquascapers. We test everything we sell 
              in our own tanks before offering it to you. No gimmicks — just quality.
            </p>
          </div>
        </FadeIn>
      </div>

      <FadeIn className="text-center bg-ocean-gradient rounded-2xl p-12">
        <p className="font-display text-3xl md:text-4xl text-white mb-4">
          Bring Nature Into Your Space
        </p>
        <p className="text-gray-200 text-lg max-w-2xl mx-auto">
          That&apos;s not just our tagline — it&apos;s our commitment to every aquascaper who chooses AquaCraft.
        </p>
      </FadeIn>
    </div>
  );
}
