const API_BASE = process.env.NEXT_PUBLIC_API_URL || "";

export interface ApiProduct {
  id: string;
  slug: string;
  title: string;
  price: number;
  images: string[];
  category: string;
}

export const api = {
  auth: {
    login: async (email: string, password: string) => {
      const res = await fetch(`${API_BASE}/api/auth/login`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password }),
      });
      return res.json();
    },
    register: async (name: string, email: string, password: string) => {
      const res = await fetch(`${API_BASE}/api/auth/register`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name, email, password }),
      });
      return res.json();
    },
  },
  products: {
    list: async (): Promise<ApiProduct[]> => {
      const res = await fetch(`${API_BASE}/api/products`);
      return res.json();
    },
    get: async (slug: string): Promise<ApiProduct | null> => {
      const res = await fetch(`${API_BASE}/api/products/${slug}`);
      return res.json();
    },
  },
  cart: {
    get: async () => {
      const res = await fetch(`${API_BASE}/api/cart`);
      return res.json();
    },
  },
  checkout: {
    create: async (data: unknown) => {
      const res = await fetch(`${API_BASE}/api/checkout`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data),
      });
      return res.json();
    },
  },
};
