import { Hero } from "@/components/landing/hero";
import { Features } from "@/components/landing/features";
import { AIDemo } from "@/components/landing/ai-demo";
import { Testimonials } from "@/components/landing/testimonials";
import { Pricing } from "@/components/landing/pricing";
import { FAQ } from "@/components/landing/faq";

export default function LandingPage() {
  return (
    <>
      <Hero />
      <Features />
      <AIDemo />
      <Testimonials />
      <Pricing />
      <FAQ />
    </>
  );
}
