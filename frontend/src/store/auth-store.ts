import { create } from "zustand";
import { persist } from "zustand/middleware";
import Cookies from "js-cookie";
import type { AuthResponse, User } from "@/types/auth";

interface AuthState {
  user: User | null;
  isAuthenticated: boolean;
  setSession: (auth: AuthResponse) => void;
  setUser: (user: User) => void;
  clearSession: () => void;
}

export const useAuthStore = create<AuthState>()(
  persist(
    (set) => ({
      user: null,
      isAuthenticated: false,

      setSession: (auth) => {
        Cookies.set("access_token", auth.tokens.access_token, { expires: 1, secure: true, sameSite: "strict" });
        Cookies.set("refresh_token", auth.tokens.refresh_token, { expires: 7, secure: true, sameSite: "strict" });
        set({ user: auth.user, isAuthenticated: true });
      },

      setUser: (user) => set({ user, isAuthenticated: true }),

      clearSession: () => {
        Cookies.remove("access_token");
        Cookies.remove("refresh_token");
        set({ user: null, isAuthenticated: false });
      },
    }),
    { name: "taxgpt-auth" }
  )
);
