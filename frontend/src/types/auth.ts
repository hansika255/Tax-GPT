export interface User {
  id: string;
  full_name: string;
  email: string;
  avatar_url?: string | null;
  role: "user" | "admin";
  is_verified: boolean;
}

export interface Tokens {
  access_token: string;
  refresh_token: string;
  token_type: string;
}

export interface AuthResponse {
  user: User;
  tokens: Tokens;
}

export interface ApiErrorResponse {
  detail: string | { msg: string }[];
}
