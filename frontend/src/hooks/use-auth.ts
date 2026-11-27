"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { toast } from "sonner";
import { authService } from "@/services/auth.service";
import { useAuthStore } from "@/store/auth-store";
import type { ApiErrorResponse } from "@/types/auth";
import { AxiosError } from "axios";

function extractError(error: unknown, fallback: string): string {
  const axiosError = error as AxiosError<ApiErrorResponse>;
  const detail = axiosError.response?.data?.detail;
  if (typeof detail === "string") return detail;
  if (Array.isArray(detail) && detail[0]?.msg) return detail[0].msg;
  return fallback;
}

export function useAuth() {
  const router = useRouter();
  const [isLoading, setIsLoading] = useState(false);
  const { setSession, clearSession, user, isAuthenticated } = useAuthStore();

  async function signup(fullName: string, email: string, password: string) {
    setIsLoading(true);
    try {
      await authService.signup(fullName, email, password);
      toast.success("Account created! Check your email for a verification code.");
      router.push(`/verify-otp?email=${encodeURIComponent(email)}`);
    } catch (error) {
      toast.error(extractError(error, "Signup failed. Please try again."));
      throw error;
    } finally {
      setIsLoading(false);
    }
  }

  async function verifyOtp(email: string, otp: string) {
    setIsLoading(true);
    try {
      const data = await authService.verifyOtp(email, otp);
      setSession(data);
      toast.success("Email verified! Welcome to TaxGPT.");
      router.push("/dashboard");
    } catch (error) {
      toast.error(extractError(error, "Invalid or expired code."));
      throw error;
    } finally {
      setIsLoading(false);
    }
  }

  async function login(email: string, password: string) {
    setIsLoading(true);
    try {
      const data = await authService.login(email, password);
      setSession(data);
      toast.success(`Welcome back, ${data.user.full_name.split(" ")[0]}!`);
      router.push("/dashboard");
    } catch (error) {
      toast.error(extractError(error, "Invalid email or password."));
      throw error;
    } finally {
      setIsLoading(false);
    }
  }

  async function loginWithGoogle(idToken: string) {
    setIsLoading(true);
    try {
      const data = await authService.loginWithGoogle(idToken);
      setSession(data);
      toast.success(`Welcome, ${data.user.full_name.split(" ")[0]}!`);
      router.push("/dashboard");
    } catch (error) {
      toast.error(extractError(error, "Google sign-in failed."));
      throw error;
    } finally {
      setIsLoading(false);
    }
  }

  async function forgotPassword(email: string) {
    setIsLoading(true);
    try {
      await authService.forgotPassword(email);
      toast.success("If an account exists, a reset link has been sent.");
    } catch (error) {
      toast.error(extractError(error, "Something went wrong."));
      throw error;
    } finally {
      setIsLoading(false);
    }
  }

  async function resendOtp(email: string) {
    try {
      await authService.resendOtp(email);
      toast.success("New verification code sent.");
    } catch (error) {
      toast.error(extractError(error, "Could not resend code."));
      throw error;
    }
  }

  function logout() {
    clearSession();
    router.push("/login");
  }

  return {
    user,
    isAuthenticated,
    isLoading,
    signup,
    verifyOtp,
    resendOtp,
    login,
    loginWithGoogle,
    forgotPassword,
    logout,
  };
}
