import { Pricing } from "@/components/landing/pricing";
import { FAQ } from "@/components/landing/faq";

export const metadata = { title: "Pricing — TaxGPT" };

export default function PricingPage() {
  return (
    <div className="pt-12">
      <Pricing />
      <FAQ />
    </div>
  );
}
