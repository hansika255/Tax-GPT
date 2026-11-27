import { NextRequest, NextResponse } from "next/server";

const PROTECTED_PREFIXES = [
  "/dashboard",
  "/calculator",
  "/planner",
  "/chat",
  "/documents",
  "/reports",
  "/knowledge-base",
  "/compliance",
  "/profile",
  "/settings",
  "/admin",
];

const AUTH_PAGES = ["/login", "/signup", "/forgot-password", "/verify-otp"];

export function middleware(request: NextRequest) {
  const { pathname } = request.nextUrl;
  const accessToken = request.cookies.get("access_token")?.value;

  const isProtected = PROTECTED_PREFIXES.some((prefix) => pathname.startsWith(prefix));
  const isAuthPage = AUTH_PAGES.some((page) => pathname.startsWith(page));

  if (isProtected && !accessToken) {
    const loginUrl = new URL("/login", request.url);
    loginUrl.searchParams.set("next", pathname);
    return NextResponse.redirect(loginUrl);
  }

  if (isAuthPage && accessToken) {
    return NextResponse.redirect(new URL("/dashboard", request.url));
  }

  return NextResponse.next();
}

export const config = {
  matcher: [
    "/dashboard/:path*",
    "/calculator/:path*",
    "/planner/:path*",
    "/chat/:path*",
    "/documents/:path*",
    "/reports/:path*",
    "/knowledge-base/:path*",
    "/compliance/:path*",
    "/profile/:path*",
    "/settings/:path*",
    "/admin/:path*",
    "/login",
    "/signup",
    "/forgot-password",
    "/verify-otp",
  ],
};
