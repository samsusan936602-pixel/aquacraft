"use client";

import { useEffect } from "react";
import { useRouter } from "next/navigation";
import Link from "next/link";
import { Package, Heart, MapPin, CreditCard, Bell, Settings, LogOut } from "lucide-react";
import { useAuthStore } from "@/lib/store/auth";

const menuItems = [
  { icon: Package, label: "Orders", href: "/account" },
  { icon: Heart, label: "Wishlist", href: "/account" },
  { icon: MapPin, label: "Addresses", href: "/account" },
  { icon: CreditCard, label: "Payment", href: "/account" },
  { icon: Bell, label: "Notifications", href: "/account" },
  { icon: Settings, label: "Settings", href: "/account" },
];

export default function AccountPage() {
  const { user, logout } = useAuthStore();
  const router = useRouter();

  useEffect(() => {
    if (!user) router.push("/account/login");
  }, [user, router]);

  if (!user) return null;

  return (
    <div className="container-custom py-10">
      <div className="bg-bg-secondary rounded-xl p-8 mb-8 flex items-center gap-4">
        <div className="w-16 h-16 rounded-full bg-gold-gradient flex items-center justify-center text-white text-2xl font-bold">
          {user.name.charAt(0).toUpperCase()}
        </div>
        <div>
          <h1 className="font-display text-2xl tracking-wider">{user.name.toUpperCase()}</h1>
          <p className="text-text-muted text-sm">{user.email}</p>
        </div>
        <button onClick={() => { logout(); router.push("/"); }} className="ml-auto flex items-center gap-2 text-text-muted hover:text-red-400 transition-colors">
          <LogOut className="w-4 h-4" /> Logout
        </button>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
        {menuItems.map((item) => (
          <Link key={item.label} href={item.href} className="bg-bg-secondary rounded-xl p-6 hover-lift flex items-center gap-4">
            <div className="w-12 h-12 rounded-full bg-bg-elevated flex items-center justify-center">
              <item.icon className="w-5 h-5 text-gold" />
            </div>
            <span className="text-text-primary font-medium">{item.label}</span>
          </Link>
        ))}
      </div>
    </div>
  );
}
