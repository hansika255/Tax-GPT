import { Features } from "@/components/landing/features";
import { AIDemo } from "@/components/landing/ai-demo";

export const metadata = { title: "Features — TaxGPT" };

export default function FeaturesPage() {
  return (
    <div className="pt-12">
      <div className="container text-center">
        <h1 className="text-4xl font-semibold tracking-tight md:text-5xl">
          Built to make Indian taxes <span className="text-gradient">effortless</span>
        </h1>
      </div>
      <Features />
      <AIDemo />
    </div>
  );
}
