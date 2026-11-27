import { FAQ } from "@/components/landing/faq";

export const metadata = { title: "FAQ — TaxGPT" };

export default function FAQPage() {
  return (
    <div className="pt-12">
      <div className="container text-center">
        <h1 className="text-4xl font-semibold tracking-tight md:text-5xl">
          Questions, <span className="text-gradient">answered</span>
        </h1>
      </div>
      <FAQ />
    </div>
  );
}
