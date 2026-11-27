"use client";

import { useState } from "react";
import Link from "next/link";
import { Bell, Menu, LogOut, Settings, MessageCircle, Shield, User as UserIcon } from "lucide-react";
import * as DropdownMenu from "@radix-ui/react-dropdown-menu";
import { useAuthStore } from "@/store/auth-store";
import { useAuth } from "@/hooks/use-auth";
import { useDashboard, useMarkNotificationRead } from "@/hooks/use-dashboard";
import { FeedbackDialog } from "@/components/shared/feedback-dialog";
import { cn } from "@/lib/utils";

export function Topbar({ onMenuClick }: { onMenuClick: () => void }) {
  const { user } = useAuthStore();
  const { logout } = useAuth();
  const { data } = useDashboard();
  const markRead = useMarkNotificationRead();
  const [notifOpen, setNotifOpen] = useState(false);
  const [feedbackOpen, setFeedbackOpen] = useState(false);

  const unread = data?.unread_notification_count ?? 0;
  const initials = user?.full_name
    ?.split(" ")
    .map((n) => n[0])
    .slice(0, 2)
    .join("");

  return (
    <header className="flex h-16 items-center justify-between border-b border-border bg-card/60 px-4 backdrop-blur-md md:px-6">
      <button onClick={onMenuClick} className="md:hidden">
        <Menu className="h-5 w-5" />
      </button>

      <div className="hidden text-sm text-muted-foreground md:block">
        {new Date().toLocaleDateString("en-IN", { weekday: "long", year: "numeric", month: "long", day: "numeric" })}
      </div>

      <div className="flex items-center gap-4">
        <DropdownMenu.Root open={notifOpen} onOpenChange={setNotifOpen}>
          <DropdownMenu.Trigger asChild>
            <button className="relative rounded-full p-2 hover:bg-muted">
              <Bell className="h-5 w-5" />
              {unread > 0 && (
                <span className="absolute right-1 top-1 flex h-4 w-4 items-center justify-center rounded-full bg-red-500 text-[10px] font-medium text-white">
                  {unread > 9 ? "9+" : unread}
                </span>
              )}
            </button>
          </DropdownMenu.Trigger>
          <DropdownMenu.Portal>
            <DropdownMenu.Content
              align="end"
              sideOffset={8}
              className="glass z-50 w-80 rounded-xl p-2 shadow-soft"
            >
              <div className="px-2 py-1.5 text-sm font-medium">Notifications</div>
              {data?.notifications.length ? (
                <div className="max-h-80 space-y-1 overflow-y-auto">
                  {data.notifications.map((n) => (
                    <button
                      key={n.id}
                      onClick={() => !n.is_read && markRead(n.id)}
                      className={cn(
                        "block w-full rounded-lg px-2 py-2 text-left text-sm transition-colors hover:bg-muted",
                        !n.is_read && "bg-primary-50 dark:bg-primary-900/20"
                      )}
                    >
                      <div className="font-medium">{n.title}</div>
                      <div className="text-xs text-muted-foreground">{n.message}</div>
                    </button>
                  ))}
                </div>
              ) : (
                <div className="px-2 py-6 text-center text-sm text-muted-foreground">You&apos;re all caught up.</div>
              )}
            </DropdownMenu.Content>
          </DropdownMenu.Portal>
        </DropdownMenu.Root>

        <DropdownMenu.Root>
          <DropdownMenu.Trigger asChild>
            <button className="flex items-center gap-2 rounded-full">
              <div className="flex h-9 w-9 items-center justify-center rounded-full bg-brand-gradient text-xs font-semibold text-white">
                {initials || <UserIcon className="h-4 w-4" />}
              </div>
            </button>
          </DropdownMenu.Trigger>
          <DropdownMenu.Portal>
            <DropdownMenu.Content align="end" sideOffset={8} className="glass z-50 w-56 rounded-xl p-2 shadow-soft">
              <div className="px-2 py-1.5">
                <div className="text-sm font-medium">{user?.full_name}</div>
                <div className="text-xs text-muted-foreground">{user?.email}</div>
              </div>
              <div className="my-1 h-px bg-border" />
              <DropdownMenu.Item asChild>
                <Link href="/profile" className="flex items-center gap-2 rounded-lg px-2 py-2 text-sm hover:bg-muted">
                  <UserIcon className="h-4 w-4" /> Profile
                </Link>
              </DropdownMenu.Item>
              {user?.role === "admin" && (
                <DropdownMenu.Item asChild>
                  <Link href="/admin" className="flex items-center gap-2 rounded-lg px-2 py-2 text-sm hover:bg-muted">
                    <Shield className="h-4 w-4" /> Admin Panel
                  </Link>
                </DropdownMenu.Item>
              )}
              <DropdownMenu.Item asChild>
                <Link href="/settings" className="flex items-center gap-2 rounded-lg px-2 py-2 text-sm hover:bg-muted">
                  <Settings className="h-4 w-4" /> Settings
                </Link>
              </DropdownMenu.Item>
              <DropdownMenu.Item
                onClick={() => setFeedbackOpen(true)}
                className="flex items-center gap-2 rounded-lg px-2 py-2 text-sm hover:bg-muted"
              >
                <MessageCircle className="h-4 w-4" /> Send feedback
              </DropdownMenu.Item>
              <div className="my-1 h-px bg-border" />
              <DropdownMenu.Item
                onClick={logout}
                className="flex items-center gap-2 rounded-lg px-2 py-2 text-sm text-red-500 hover:bg-red-50 dark:hover:bg-red-950/30"
              >
                <LogOut className="h-4 w-4" /> Log out
              </DropdownMenu.Item>
            </DropdownMenu.Content>
          </DropdownMenu.Portal>
        </DropdownMenu.Root>
      </div>

      <FeedbackDialog open={feedbackOpen} onOpenChange={setFeedbackOpen} />
    </header>
  );
}
