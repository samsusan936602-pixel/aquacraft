"use client";

import { create } from "zustand";
import { persist } from "zustand/middleware";

export interface User {
  id: string;
  email: string;
  name: string;
}

interface AuthState {
  user: User | null;
  isLoading: boolean;
  login: (email: string, password: string) => Promise<void>;
  register: (name: string, email: string, password: string) => Promise<void>;
  logout: () => void;
}

export const useAuthStore = create<AuthState>()(
  persist(
    (set) => ({
      user: null,
      isLoading: false,
      login: async (email: string, _password: string) => {
        set({ isLoading: true });
        await new Promise((r) => setTimeout(r, 300));
        set({
          user: { id: crypto.randomUUID(), email, name: email.split("@")[0] },
          isLoading: false,
        });
      },
      register: async (name: string, email: string, _password: string) => {
        set({ isLoading: true });
        await new Promise((r) => setTimeout(r, 300));
        set({ user: { id: crypto.randomUUID(), email, name }, isLoading: false });
      },
      logout: () => set({ user: null }),
    }),
    { name: "aquacraft-auth" }
  )
);
