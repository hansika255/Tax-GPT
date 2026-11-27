import { api } from "@/lib/api-client";
import type { AuthResponse } from "@/types/auth";

export const authService = {
  async signup(full_name: string, email: string, password: string) {
    const { data } = await api.post<{ message: string }>("/auth/signup", { full_name, email, password });
    return data;
  },

  async verifyOtp(email: string, otp: string) {
    const { data } = await api.post<AuthResponse>("/auth/verify-otp", { email, otp });
    return data;
  },

  async resendOtp(email: string) {
    const { data } = await api.post<{ message: string }>("/auth/resend-otp", { email });
    return data;
  },

  async login(email: string, password: string) {
    const { data } = await api.post<AuthResponse>("/auth/login", { email, password });
    return data;
  },

  async loginWithGoogle(id_token: string) {
    const { data } = await api.post<AuthResponse>("/auth/google", { id_token });
    return data;
  },

  async forgotPassword(email: string) {
    const { data } = await api.post<{ message: string }>("/auth/forgot-password", { email });
    return data;
  },

  async resetPassword(token: string, new_password: string) {
    const { data } = await api.post<{ message: string }>("/auth/reset-password", { token, new_password });
    return data;
  },

  async getMe() {
    const { data } = await api.get("/auth/me");
    return data;
  },

  async logout() {
    const { data } = await api.post<{ message: string }>("/auth/logout");
    return data;
  },
};
