"use client";

import { useState } from "react";
import { Globe2, Mail, MapPin, Phone, Send } from "lucide-react";
import { FadeIn } from "@/components/animations/FadeIn";
import { useToastStore } from "@/lib/store/toast";

const contactInfo = [
  { icon: Mail, label: "Customer Support", value: "support@carvontrade.com", href: "mailto:support@carvontrade.com" },
  { icon: Phone, label: "Customer Support", value: "(413) 667-9591", href: "tel:+14136679591" },
  { icon: MapPin, label: "Business Mailing Address", value: "CARVON TRADE LLC · 406 South Jordan Pkwy Suite 100, South Jordan, UT 84095" },
  { icon: Globe2, label: "Website", value: "carvontrade.com", href: "https://carvontrade.com" },
];

export default function ContactPage() {
  const [form, setForm] = useState({ name: "", email: "", subject: "", message: "" });
  const addToast = useToastStore((s) => s.addToast);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    const query = new URLSearchParams({
      subject: form.subject,
      body: `Name: ${form.name}\nEmail: ${form.email}\n\n${form.message}`,
    });
    window.location.href = `mailto:support@carvontrade.com?${query.toString()}`;
    addToast("Opening your email app to contact support.", "success");
  };

  return (
    <div className="container-custom py-20">
      <FadeIn className="text-center mb-12">
        <p className="text-aqua text-sm tracking-widest uppercase mb-2">Get in Touch</p>
        <h1 className="font-display text-4xl md:text-5xl text-ocean">Contact Us</h1>
      </FadeIn>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8 max-w-5xl mx-auto">
        <FadeIn className="lg:col-span-1">
          <div className="space-y-6">
            {contactInfo.map((info) => (
              <div key={info.label} className="bg-white rounded-xl p-6 border border-border text-center">
                <div className="w-12 h-12 rounded-full bg-ocean-gradient flex items-center justify-center mx-auto mb-3">
                  <info.icon className="w-5 h-5 text-white" />
                </div>
                <h3 className="font-semibold text-ocean mb-1">{info.label}</h3>
                {info.href ? (
                  <a href={info.href} className="text-text-secondary text-sm hover:text-aqua transition-colors break-words">
                    {info.value}
                  </a>
                ) : (
                  <p className="text-text-secondary text-sm leading-6">{info.value}</p>
                )}
              </div>
            ))}
          </div>
        </FadeIn>

        <FadeIn delay={0.1} className="lg:col-span-2">
          <form onSubmit={handleSubmit} className="bg-white rounded-xl p-8 border border-border space-y-4">
            <div className="rounded-xl border border-aqua/30 bg-aqua/10 p-4 text-sm leading-6 text-ocean">
              Messages are addressed to <a href="mailto:support@carvontrade.com" className="font-semibold underline underline-offset-2">support@carvontrade.com</a>.
              Submitting this form opens your email app with the details prefilled.
            </div>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-medium text-text-secondary mb-1">Name</label>
                <input
                  type="text"
                  required
                  value={form.name}
                  onChange={(e) => setForm({ ...form, name: e.target.value })}
                  className="w-full bg-bg-elevated border border-border rounded-lg px-4 py-2.5 text-text-primary focus:outline-none focus:border-aqua"
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-text-secondary mb-1">Email</label>
                <input
                  type="email"
                  required
                  value={form.email}
                  onChange={(e) => setForm({ ...form, email: e.target.value })}
                  className="w-full bg-bg-elevated border border-border rounded-lg px-4 py-2.5 text-text-primary focus:outline-none focus:border-aqua"
                />
              </div>
            </div>
            <div>
              <label className="block text-sm font-medium text-text-secondary mb-1">Subject</label>
              <input
                type="text"
                required
                value={form.subject}
                onChange={(e) => setForm({ ...form, subject: e.target.value })}
                className="w-full bg-bg-elevated border border-border rounded-lg px-4 py-2.5 text-text-primary focus:outline-none focus:border-aqua"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-text-secondary mb-1">Message</label>
              <textarea
                required
                rows={5}
                value={form.message}
                onChange={(e) => setForm({ ...form, message: e.target.value })}
                className="w-full bg-bg-elevated border border-border rounded-lg px-4 py-2.5 text-text-primary focus:outline-none focus:border-aqua resize-none"
              />
            </div>
            <button
              type="submit"
              className="bg-ocean-gradient text-white px-8 py-3 rounded-lg font-semibold hover:opacity-90 transition-opacity inline-flex items-center gap-2"
            >
              Email Support <Send className="w-4 h-4" />
            </button>
          </form>
        </FadeIn>
      </div>
    </div>
  );
}
