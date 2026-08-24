import type { ReactNode } from "react";
import Link from "next/link";
import { ArrowRight, CircleHelp } from "lucide-react";
import { FadeIn } from "@/components/animations/FadeIn";

export interface PolicySection {
  id: string;
  title: string;
  content: ReactNode;
}

interface PolicyPageProps {
  eyebrow: string;
  title: string;
  summary: string;
  lastUpdated: string;
  sections: PolicySection[];
  notice?: ReactNode;
  relatedLinks: Array<{ href: string; label: string }>;
}

export function PolicyPage({
  eyebrow,
  title,
  summary,
  lastUpdated,
  sections,
  notice,
  relatedLinks,
}: PolicyPageProps) {
  return (
    <div className="container-custom py-12 md:py-20">
      <FadeIn>
        <header className="max-w-3xl mb-10 md:mb-14">
          <p className="text-aqua text-sm font-semibold tracking-[0.2em] uppercase mb-3">
            {eyebrow}
          </p>
          <h1 className="font-display text-4xl md:text-5xl text-ocean mb-4">{title}</h1>
          <p className="text-lg leading-8 text-text-secondary">{summary}</p>
          <p className="mt-4 text-sm text-text-muted">Last updated: {lastUpdated}</p>
        </header>

        {notice ? (
          <div className="max-w-3xl mb-10 rounded-2xl border border-aqua/30 bg-aqua/10 p-5 text-sm leading-6 text-ocean">
            {notice}
          </div>
        ) : null}

        <div className="grid gap-10 lg:grid-cols-[220px_minmax(0,1fr)] lg:gap-16">
          <aside className="lg:sticky lg:top-28 lg:self-start" aria-label="Policy sections">
            <p className="mb-3 text-xs font-semibold uppercase tracking-[0.18em] text-text-muted">
              On this page
            </p>
            <nav>
              <ul className="space-y-2 border-l border-border">
                {sections.map((section) => (
                  <li key={section.id}>
                    <a
                      href={`#${section.id}`}
                      className="block border-l-2 border-transparent py-1.5 pl-4 text-sm text-text-secondary transition-colors hover:border-aqua hover:text-ocean focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-aqua focus-visible:ring-offset-2"
                    >
                      {section.title}
                    </a>
                  </li>
                ))}
              </ul>
            </nav>
          </aside>

          <article className="min-w-0 max-w-3xl">
            <div className="space-y-10">
              {sections.map((section) => (
                <section key={section.id} id={section.id} className="scroll-mt-28">
                  <h2 className="font-display text-2xl text-ocean mb-3">{section.title}</h2>
                  <div className="space-y-4 text-[15px] leading-7 text-text-secondary [&_a]:font-medium [&_a]:text-ocean [&_a]:underline [&_a]:decoration-aqua [&_a]:decoration-2 [&_a]:underline-offset-4 [&_li]:pl-1 [&_strong]:font-semibold [&_strong]:text-text-primary">
                    {section.content}
                  </div>
                </section>
              ))}
            </div>

            <section className="mt-14 border-t border-border pt-8" aria-labelledby="related-policies">
              <h2 id="related-policies" className="font-display text-2xl text-ocean mb-4">
                Related policies
              </h2>
              <div className="grid gap-3 sm:grid-cols-2">
                {relatedLinks.map((link) => (
                  <Link
                    key={link.href}
                    href={link.href}
                    className="group flex items-center justify-between rounded-xl border border-border bg-white px-4 py-3 text-sm font-medium text-ocean transition-colors hover:border-aqua focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-aqua focus-visible:ring-offset-2"
                  >
                    {link.label}
                    <ArrowRight className="h-4 w-4 transition-transform group-hover:translate-x-0.5" aria-hidden="true" />
                  </Link>
                ))}
              </div>
            </section>

            <section className="mt-8 flex gap-4 rounded-2xl bg-ocean p-6 text-white" aria-labelledby="policy-help">
              <CircleHelp className="mt-0.5 h-5 w-5 shrink-0 text-aqua-glow" aria-hidden="true" />
              <div>
                <h2 id="policy-help" className="font-semibold">
                  Need help with this policy?
                </h2>
                <p className="mt-1 text-sm leading-6 text-white/75">
                  Use our{" "}
                  <Link
                    href="/contact"
                    className="font-semibold text-white underline decoration-aqua underline-offset-4 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-aqua"
                  >
                    Contact page
                  </Link>
                  . Monitored support details will be published before the store accepts live orders.
                </p>
              </div>
            </section>
          </article>
        </div>
      </FadeIn>
    </div>
  );
}
