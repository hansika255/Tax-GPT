import { Navbar } from "@/components/landing/navbar";
import { Footer } from "@/components/landing/footer";

export default function MarketingLayout({ children }: { children: React.ReactNode }) {
  return (
    <div className="min-h-screen bg-white dark:bg-[#05070f]">
      <Navbar />
      <main>{children}</main>
      <Footer />
    </div>
  );
}
