"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import {
  LayoutDashboard,
  Calculator,
  PiggyBank,
  MessageSquareText,
  FileScan,
  FileText,
  BookOpenCheck,
  ShieldCheck,
  User,
  Settings,
  X,
} from "lucide-react";
import { cn } from "@/lib/utils";

const NAV_SECTIONS = [
  {
    items: [{ label: "Dashboard", href: "/dashboard", icon: LayoutDashboard }],
  },
  {
    heading: "Tax Tools",
    items: [
      { label: "Tax Calculator", href: "/calculator", icon: Calculator },
      { label: "Tax Saving Planner", href: "/planner", icon: PiggyBank },
      { label: "AI Chat Assistant", href: "/chat", icon: MessageSquareText },
    ],
  },
  {
    heading: "Documents",
    items: [
      { label: "Document Upload", href: "/documents", icon: FileScan },
      { label: "Tax Report", href: "/reports", icon: FileText },
    ],
  },
  {
    heading: "Resources",
    items: [
      { label: "Knowledge Base", href: "/knowledge-base", icon: BookOpenCheck },
      { label: "Compliance Center", href: "/compliance", icon: ShieldCheck },
    ],
  },
  {
    heading: "Account",
    items: [
      { label: "Profile", href: "/profile", icon: User },
      { label: "Settings", href: "/settings", icon: Settings },
    ],
  },
];

export function Sidebar({ onClose }: { onClose?: () => void }) {
  const pathname = usePathname();

  return (
    <aside className="flex h-full w-64 flex-col border-r border-border bg-card">
      <div className="flex h-16 items-center justify-between px-6">
        <Link href="/dashboard" className="flex items-center gap-2">
          <div className="h-7 w-7 rounded-lg bg-brand-gradient" />
          <span className="text-lg font-semibold">TaxGPT</span>
        </Link>
        {onClose && (
          <button onClick={onClose} className="md:hidden">
            <X className="h-5 w-5" />
          </button>
        )}
      </div>

      <nav className="flex-1 space-y-6 overflow-y-auto px-3 py-4">
        {NAV_SECTIONS.map((section, i) => (
          <div key={i}>
            {section.heading && (
              <div className="px-3 pb-2 text-xs font-medium uppercase tracking-wider text-muted-foreground">
                {section.heading}
              </div>
            )}
            <div className="space-y-1">
              {section.items.map((item) => {
                const active = pathname === item.href;
                return (
                  <Link
                    key={item.href}
                    href={item.href}
                    onClick={onClose}
                    className={cn(
                      "flex items-center gap-3 rounded-xl px-3 py-2.5 text-sm transition-colors",
                      active
                        ? "bg-brand-gradient text-white shadow-glow"
                        : "text-foreground/70 hover:bg-muted hover:text-foreground"
                    )}
                  >
                    <item.icon className="h-4 w-4" />
                    {item.label}
                  </Link>
                );
              })}
            </div>
          </div>
        ))}
      </nav>
    </aside>
  );
}
