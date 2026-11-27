"use client";

import { Suspense, useEffect, useRef, useState } from "react";
import { useSearchParams } from "next/navigation";
import Link from "next/link";

import { AuthCard } from "@/components/layout/auth-card";
import { Button } from "@/components/ui/button";
import { useAuth } from "@/hooks/use-auth";

const OTP_LENGTH = 6;
const RESEND_COOLDOWN_SECONDS = 30;

function VerifyOtpForm() {
  const searchParams = useSearchParams();
  const email = searchParams.get("email") ?? "";
  const { verifyOtp, resendOtp, isLoading } = useAuth();

  const [digits, setDigits] = useState<string[]>(Array(OTP_LENGTH).fill(""));
  const [cooldown, setCooldown] = useState(RESEND_COOLDOWN_SECONDS);
  const inputRefs = useRef<(HTMLInputElement | null)[]>([]);

  useEffect(() => {
    if (cooldown <= 0) return;
    const timer = setInterval(() => setCooldown((c) => c - 1), 1000);
    return () => clearInterval(timer);
  }, [cooldown]);

  function handleChange(index: number, value: string) {
    if (!/^\d*$/.test(value)) return;
    const next = [...digits];
    next[index] = value.slice(-1);
    setDigits(next);
    if (value && index < OTP_LENGTH - 1) inputRefs.current[index + 1]?.focus();
  }

  function handleKeyDown(index: number, e: React.KeyboardEvent<HTMLInputElement>) {
    if (e.key === "Backspace" && !digits[index] && index > 0) {
      inputRefs.current[index - 1]?.focus();
    }
  }

  function handlePaste(e: React.ClipboardEvent<HTMLInputElement>) {
    const pasted = e.clipboardData.getData("text").trim().slice(0, OTP_LENGTH);
    if (!/^\d+$/.test(pasted)) return;
    e.preventDefault();
    setDigits(pasted.padEnd(OTP_LENGTH, " ").split("").map((c) => (c === " " ? "" : c)));
    inputRefs.current[Math.min(pasted.length, OTP_LENGTH - 1)]?.focus();
  }

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    const otp = digits.join("");
    if (otp.length !== OTP_LENGTH) return;
    await verifyOtp(email, otp).catch(() => {});
  }

  async function handleResend() {
    await resendOtp(email).catch(() => {});
    setCooldown(RESEND_COOLDOWN_SECONDS);
    setDigits(Array(OTP_LENGTH).fill(""));
    inputRefs.current[0]?.focus();
  }

  return (
    <AuthCard
      title="Verify your email"
      subtitle={email ? `Enter the 6-digit code sent to ${email}` : "Enter the 6-digit code sent to your email"}
      footer={
        <>
          Wrong email?{" "}
          <Link href="/signup" className="font-medium text-primary-600 hover:underline">
            Go back
          </Link>
        </>
      }
    >
      <form onSubmit={handleSubmit} className="space-y-6">
        <div className="flex justify-between gap-2" onPaste={handlePaste}>
          {digits.map((digit, i) => (
            <input
              key={i}
              ref={(el) => {
                inputRefs.current[i] = el;
              }}
              value={digit}
              onChange={(e) => handleChange(i, e.target.value)}
              onKeyDown={(e) => handleKeyDown(i, e)}
              inputMode="numeric"
              maxLength={1}
              className="h-14 w-12 rounded-xl border border-border bg-white/70 dark:bg-white/5 text-center text-xl font-semibold focus:outline-none focus:ring-2 focus:ring-primary-500/40 focus:border-primary-500"
            />
          ))}
        </div>

        <Button type="submit" className="w-full" isLoading={isLoading} disabled={digits.join("").length !== OTP_LENGTH}>
          Verify email
        </Button>

        <div className="text-center text-sm text-muted-foreground">
          {cooldown > 0 ? (
            <span>Resend code in {cooldown}s</span>
          ) : (
            <button type="button" onClick={handleResend} className="font-medium text-primary-600 hover:underline">
              Resend code
            </button>
          )}
        </div>
      </form>
    </AuthCard>
  );
}

export default function VerifyOtpPage() {
  return (
    <Suspense fallback={null}>
      <VerifyOtpForm />
    </Suspense>
  );
}
