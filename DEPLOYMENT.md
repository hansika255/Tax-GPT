# TaxGPT: Setup & Deployment Guide

This guide takes you from the zip file to a live site:

**VS Code (local) → MongoDB Atlas → GitHub → Render (backend) → Vercel (frontend)**

Estimated time: about 60–90 minutes the first time, mostly waiting on sign-ups and builds.

```
 Browser ──► Vercel (Next.js frontend) ──HTTPS──► Render (FastAPI in Docker) ──► MongoDB Atlas
                                                        │
                                                        ├──► OpenAI        (chat + embeddings, optional)
                                                        ├──► Cloudinary    (document storage)
                                                        └──► SMTP          (OTP / reset emails)
```

---

## 0. What you need

**Install on your computer**

| Tool | Version | Used for |
|---|---|---|
| [VS Code](https://code.visualstudio.com) | latest | editor |
| [Node.js](https://nodejs.org) | 20 LTS (18.17+ works) | frontend |
| [Python](https://www.python.org/downloads/) | 3.11 (3.10–3.12 tested) | backend |
| [Git](https://git-scm.com/downloads) | any | push to GitHub |
| [Tesseract OCR](https://github.com/UB-Mannheim/tesseract/wiki) *(optional)* | any | OCR of **scanned** documents locally. Windows: use the installer and add it to PATH. macOS: `brew install tesseract`. Ubuntu: `sudo apt install tesseract-ocr`. Not needed for text-based PDFs, and Render already has it via Docker. |

**Accounts (all have free tiers except where noted)**

| Account | Needed? | Cost |
|---|---|---|
| GitHub | required | free |
| MongoDB Atlas | required | free (M0) |
| Render | required | **~US$7/month (Starter)**, see section 7 |
| Vercel | required | free (Hobby) |
| Gmail (or any SMTP provider) | required for signup OTP emails | free |
| Google Cloud (OAuth) | optional, "Sign in with Google" | free |
| OpenAI | optional, real AI answers | pay-per-use |
| Cloudinary | **required in production** for document storage | free tier |

---

## 1. Open the project in VS Code

1. Unzip `taxgpt-final.zip`. You get a folder named `taxgpt/` containing `backend/`, `frontend/`, `render.yaml`, and this guide.
2. VS Code → **File → Open Folder…** → select the `taxgpt` folder (the one that contains `backend` and `frontend`).
3. VS Code shows *"Do you want to install the recommended extensions?"* → **Install**. (Python, Pylance, ESLint, Prettier, Tailwind CSS IntelliSense, MongoDB, Docker.)
4. Open the integrated terminal: **Terminal → New Terminal** (Ctrl+`). You'll use two terminals, one for the backend, one for the frontend (the **+** button in the terminal panel).

---

## 2. Run it locally

### 2a. Backend (terminal 1)

**macOS / Linux**
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

**Windows (PowerShell)**
```powershell
cd backend
python -m venv venv
venv\Scripts\Activate.ps1      # if blocked: Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
pip install -r requirements.txt
copy .env.example .env
```

Open `backend/.env` and set at minimum:

```ini
JWT_SECRET_KEY=<paste output of:  python -c "import secrets; print(secrets.token_urlsafe(48))">
MONGODB_URI=<your Atlas string from section 3, or mongodb://localhost:27017 if you run MongoDB locally>
MONGODB_DB_NAME=taxgpt_dev
```

Start it:
```bash
uvicorn app.main:app --reload --port 8000
```

Check it: open <http://localhost:8000/api/health> → `{"status":"ok",...}`. Interactive API docs: <http://localhost:8000/api/docs>.

In VS Code you can also press **F5** → *Backend: FastAPI (debug)* to run with breakpoints.

> **No SMTP yet?** Leave `MAIL_USERNAME` empty. In development the signup OTP code is **printed in the backend terminal** (`[DEV] SMTP not configured. OTP for you@example.com: 123456`). This fallback is disabled when `APP_ENV=production`.
> **No OpenAI key?** The chat replies with a "not configured" notice and knowledge-base search falls back to keyword search. Everything else works.

### 2b. Frontend (terminal 2)

```bash
cd frontend
npm install
cp .env.example .env.local        # Windows: copy .env.example .env.local
npm run dev
```

Open <http://localhost:3000>. Sign up → read the OTP from the backend terminal → verify → you land on the dashboard.

### 2c. Run the tests (optional)
```bash
cd backend
pip install pytest pytest-asyncio mongomock-motor
pytest -q          # 16 tests: tax engine, knowledge search, email fallback, KB startup
```

---

## 3. MongoDB Atlas setup

1. Go to <https://www.mongodb.com/cloud/atlas/register> and sign up.
2. **Create a cluster → Free (M0)** → provider **AWS**, region **Mumbai (ap-south-1)** (closest to India) → name it `taxgpt` → **Create**.
3. **Database Access** (left menu) → **Add New Database User** → *Password* authentication → username e.g. `taxgpt_app`, click **Autogenerate Secure Password** and **copy it** → role **Read and write to any database** → **Add User**.
   - Prefer letters/digits in the password. If it contains `@ : / # ?` you must URL-encode it in the connection string (`@` → `%40`, `#` → `%23`).
4. **Network Access** → **Add IP Address**:
   - For local development: **Add Current IP Address**.
   - For Render: **Allow Access From Anywhere** (`0.0.0.0/0`). Render's outbound IPs aren't fixed on the Starter plan, so this is the simple option; the database user's strong password is what protects you. (You can tighten it later using the outbound IP ranges shown in Render's dashboard.)
5. **Database** (left menu) → **Connect** on your cluster → **Drivers** → Python → copy the string:
   ```
   mongodb+srv://taxgpt_app:<password>@taxgpt.xxxxx.mongodb.net/?retryWrites=true&w=majority
   ```
   Replace `<password>` with the password from step 3. This is your `MONGODB_URI`.
6. You do **not** create collections or indexes by hand. The app creates all indexes on startup and seeds the knowledge base on first boot.

**Browsing your data (optional):** in VS Code open the **MongoDB** extension → *Add Connection* → paste the connection string. Or use **Browse Collections** in the Atlas web UI.

Tip: use a different `MONGODB_DB_NAME` locally (`taxgpt_dev`) than in production (`taxgpt`) so test data never mixes with real data.

---

## 4. Third-party keys

### 4a. Email (required for signup in production): Gmail SMTP
1. Google Account → **Security** → turn on **2-Step Verification**.
2. Google Account → **Security** → **App passwords** → create one named `TaxGPT` → copy the 16-character password.
3. Set:
   ```ini
   MAIL_USERNAME=you@gmail.com
   MAIL_PASSWORD=<the 16-char app password, no spaces>
   MAIL_FROM=you@gmail.com
   MAIL_SERVER=smtp.gmail.com
   MAIL_PORT=587
   ```
Gmail is fine for testing. For real traffic use a transactional provider (Brevo, SendGrid, Resend, Amazon SES). They all work by changing `MAIL_SERVER`, `MAIL_PORT`, `MAIL_USERNAME`, `MAIL_PASSWORD` (the app uses STARTTLS on port 587).

### 4b. Cloudinary (required in production)
Sign up at <https://cloudinary.com> → Dashboard → copy **Cloud name**, **API Key**, **API Secret** → `CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_API_KEY`, `CLOUDINARY_API_SECRET`.
Without these, uploaded files are saved on Render's temporary disk and **disappear on every redeploy**.

### 4c. OpenAI (optional)
<https://platform.openai.com> → **API keys** → create key → add a few dollars of billing credit → `OPENAI_API_KEY`. Default models: `gpt-4o-mini` (chat) and `text-embedding-3-small` (knowledge search).

### 4d. Google sign-in (optional)
1. <https://console.cloud.google.com> → create a project.
2. **APIs & Services → OAuth consent screen** → *External* → fill app name + your email → save. While the app is in **Testing**, only emails you list under *Test users* can sign in; click **Publish app** to open it to everyone.
3. **Credentials → Create credentials → OAuth client ID → Web application**.
   - **Authorized JavaScript origins**: `http://localhost:3000` now; add your Vercel URL after section 6.
   - No redirect URI is needed (the app uses Google's ID-token flow).
4. Copy the **Client ID** → put it in **both** `GOOGLE_CLIENT_ID` (backend) and `NEXT_PUBLIC_GOOGLE_CLIENT_ID` (frontend). The client *secret* is not used.

---

## 5. Push the code to GitHub

Render and Vercel both deploy from a GitHub repo.

1. On GitHub → **New repository** → name `taxgpt` → **Private** → **don't** add a README → Create.
2. In the VS Code terminal, from the **`taxgpt` root folder** (not backend/frontend):
   ```bash
   git init
   git add .
   git commit -m "TaxGPT initial commit"
   git branch -M main
   git remote add origin https://github.com/<your-username>/taxgpt.git
   git push -u origin main
   ```
3. Confirm on GitHub that **no `.env` file** was uploaded (only `.env.example` files). The `.gitignore` files already exclude real env files; never commit secrets.

---

## 6. Deploy the backend on Render

> **Order matters:** deploy the backend first (Vercel needs its URL), then the frontend, then come back and tell the backend the frontend's URL.

### Option A: Blueprint (recommended, uses the included `render.yaml`)
1. <https://render.com> → sign up with GitHub.
2. **New → Blueprint** → connect your `taxgpt` repo → Render detects `render.yaml` and shows the `taxgpt-api` service.
3. Fill in the prompted values:
   | Variable | Value |
   |---|---|
   | `MONGODB_URI` | the Atlas string from section 3 |
   | `FRONTEND_URL` | `http://localhost:3000` for now (you'll change it in section 8) |
   | `MAIL_USERNAME` / `MAIL_PASSWORD` / `MAIL_FROM` | from section 4a |
4. Click **Apply**. The first build takes roughly 8–12 minutes (it installs OCR and the ML libraries).

### Option B: Manual
**New → Web Service** → pick the repo → **Runtime: Docker** → *Dockerfile Path* `./backend/Dockerfile`, *Docker Build Context Directory* `./backend` → Instance type **Starter** → *Health Check Path* `/api/health` → add the environment variables from the table in section 9.

### Add the optional/recommended variables
Render dashboard → **taxgpt-api → Environment → Add Environment Variable** (saving triggers an automatic redeploy):

| Key | Value |
|---|---|
| `CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_API_KEY`, `CLOUDINARY_API_SECRET` | section 4b (strongly recommended) |
| `OPENAI_API_KEY` | section 4c (for real AI answers) |
| `GOOGLE_CLIENT_ID` | section 4d |

### Verify
Open `https://<your-service>.onrender.com/api/health` → you should see `{"status":"ok","app":"TaxGPT","env":"production"}`.
In the **Logs** tab you should see `MongoDB connection established`, `MongoDB indexes ensured`, and `Knowledge base seeded on first boot: 12 articles`.

Copy the service URL; you need it next. (`/api/docs` is intentionally **disabled** in production.)

---

## 7. Deploy the frontend on Vercel

1. <https://vercel.com> → sign up with GitHub → **Add New… → Project** → import the `taxgpt` repo.
2. **Configure Project**:
   - **Framework Preset:** Next.js (auto-detected)
   - **Root Directory:** click **Edit** → select **`frontend`**  ← *important*
3. **Environment Variables:**
   | Key | Value |
   |---|---|
   | `NEXT_PUBLIC_API_BASE_URL` | `https://<your-service>.onrender.com/api/v1` (must be `https`, include `/api/v1`, no trailing slash) |
   | `NEXT_PUBLIC_GOOGLE_CLIENT_ID` | your Google Client ID (optional) |
4. **Deploy** (about 2 minutes). Copy your URL, e.g. `https://taxgpt-xyz.vercel.app`.

> `NEXT_PUBLIC_*` values are baked in at build time. If you change one later, trigger a **Redeploy** in Vercel.

---

## 8. Connect the two (CORS) and finish

1. **Render → taxgpt-api → Environment** → set `FRONTEND_URL` to your Vercel URL, e.g. `https://taxgpt-xyz.vercel.app` (exact origin: `https`, no trailing slash). For a custom domain too, comma-separate: `https://taxgpt.in,https://taxgpt-xyz.vercel.app`. Save; Render redeploys.
2. **Google Cloud → Credentials → your OAuth client** → add the Vercel URL under *Authorized JavaScript origins* (if using Google sign-in).
3. Open the Vercel URL and **sign up**. Check your inbox for the 6-digit OTP.

### Make yourself the admin
The admin panel needs an admin to promote others, so the first one is made manually. Either:

**Option 1: script (from your computer)**
```bash
cd backend
# put your ATLAS connection string in backend/.env as MONGODB_URI and use MONGODB_DB_NAME=taxgpt
python -m scripts.make_admin you@example.com
```

**Option 2: Atlas UI**
Atlas → **Browse Collections** → `taxgpt` → `users` → open your user document → change `role` from `"user"` to `"admin"` → Update.

Then **log out and log in again**. An **Admin Panel** item appears in the avatar menu (top right).

### Smoke-test checklist
- [ ] Sign up → OTP email arrives → verify → dashboard loads
- [ ] Tax Calculator → *Calculate* → regime comparison shows → *Generate full report* → download PDF and Excel
- [ ] Documents → upload a text-based PDF → status becomes *Processed*
- [ ] Knowledge Base → search "80C" → results appear
- [ ] AI Chat → send a message (reply streams in; with no `OPENAI_API_KEY` you'll get the "not configured" notice)
- [ ] Admin Panel → Overview shows counts, Users lists you
- [ ] Avatar menu → *Send feedback* → appears under Admin → Feedback

---

## 9. Environment variable reference

**Backend (Render)**

| Variable | Required | Notes |
|---|---|---|
| `APP_ENV` | yes | `production` (disables API docs, enables HSTS, disables the dev OTP fallback) |
| `JWT_SECRET_KEY` | yes | auto-generated by the blueprint. Changing it logs everyone out |
| `MONGODB_URI` | yes | Atlas string |
| `MONGODB_DB_NAME` | yes | `taxgpt` |
| `FRONTEND_URL` | yes | frontend origin(s), comma-separated, no trailing slash. Also used for the links in password-reset emails |
| `MAIL_USERNAME`, `MAIL_PASSWORD`, `MAIL_FROM` | yes | SMTP. Without it, signup cannot send OTPs in production |
| `MAIL_SERVER`, `MAIL_PORT` | no | default `smtp.gmail.com` / `587` |
| `CLOUDINARY_*` (3 vars) | recommended | document storage |
| `OPENAI_API_KEY` | optional | enables real chat + semantic search |
| `OPENAI_CHAT_MODEL`, `OPENAI_EMBEDDING_MODEL` | no | defaults set |
| `GOOGLE_CLIENT_ID` | optional | Google sign-in |

**Frontend (Vercel)**

| Variable | Required | Notes |
|---|---|---|
| `NEXT_PUBLIC_API_BASE_URL` | yes | `https://<render-url>/api/v1` |
| `NEXT_PUBLIC_GOOGLE_CLIENT_ID` | optional | same Client ID as backend |

---

## 10. Troubleshooting

| Symptom | Likely cause / fix |
|---|---|
| Browser console: **CORS error** / requests blocked | `FRONTEND_URL` on Render doesn't exactly match the site origin (check `https`, no trailing slash, no typo). Save and wait for the redeploy |
| Everything fails with *Mixed content* | `NEXT_PUBLIC_API_BASE_URL` uses `http://`. It must be `https://` in production. Redeploy Vercel after fixing |
| Backend logs: `ServerSelectionTimeoutError` | Atlas **Network Access** doesn't allow Render (add `0.0.0.0/0`), or the password has unencoded special characters |
| Backend logs: `Authentication failed` (Mongo) | Wrong DB user/password in `MONGODB_URI` |
| Signup returns an error / no OTP email | SMTP not configured or wrong. Gmail needs an **App Password** (not your normal password). Check Render logs. Also check spam |
| First request after idle takes ~30–60 s | Render free instances sleep; Starter doesn't. First load after a deploy can also be slow |
| Render build fails or service restarts (out of memory) | You're on the 512 MB free plan. Use **Starter** |
| Google button: *"origin not allowed"* | Add the exact site URL under *Authorized JavaScript origins*; wait a few minutes; make sure the Client ID matches in both backend and frontend |
| Chat says *"assistant isn't fully configured"* | `OPENAI_API_KEY` isn't set on Render |
| Uploaded document shows no "View original file" link / files vanish | Cloudinary isn't configured, so files are on temporary disk |
| `/api/docs` returns 404 in production | Intentional. Set `APP_ENV=development` temporarily if you really need it |
| Admin Panel link missing after promoting yourself | Log out and in again (the role is read from your login token) |
| Too many requests (429) | Rate limits on auth endpoints (≈10/min per IP). Wait a minute |
| `pytesseract.TesseractNotFoundError` locally | Install Tesseract (section 0). Only affects scanned/image documents |
| Windows: `Activate.ps1 cannot be loaded` | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |

---

## 11. Updating the live site

Push to `main` and both platforms redeploy automatically:
```bash
git add . && git commit -m "your change" && git push
```
Backend env var changes on Render redeploy automatically. Frontend env var changes need a manual **Redeploy** on Vercel. The included GitHub Actions workflow (`.github/workflows/ci.yml`) runs backend tests plus frontend type-check, lint, and build on every push.

---

## 12. Costs (approximate)

| Service | Plan | Cost |
|---|---|---|
| MongoDB Atlas | M0 | free (512 MB) |
| Vercel | Hobby | free (non-commercial use; Pro for commercial) |
| Render | Starter | ~US$7/month |
| Cloudinary | Free | free |
| OpenAI | pay-per-use | `gpt-4o-mini` is cheap; typically cents per hundred chats |

---

## 13. Known gaps: read before you ship publicly

Be aware of what is **not** built yet:

- **Placeholder pages** ("Coming soon"): **Tax Saving Planner** (`/planner`), **Compliance Center** (`/compliance`), **User Profile** (`/profile`), **Settings** (`/settings`).
- Because there's no Profile page, a user's **PAN can't be saved**, so the dashboard's "Complete your profile" progress step never completes. The "Generate your tax report" step is also not wired to the dashboard yet.
- The dashboard's **AI Recommendations** and **Notifications** cards read from the database, but nothing generates those records yet, so they show empty states.
- Footer links to `/about`, `/blog`, `/careers`, `/contact`, `/privacy`, `/terms`, `/security` lead to 404s. **Add real Privacy Policy and Terms pages before collecting real users' financial documents.**
- The landing page's testimonials, stats, and pricing plans are **sample content**; the pricing buttons don't process payments. Replace or remove them before launch.
- **Tax rules are for FY 2025-26** and live in `backend/app/services/tax_engine/config.py`. Verify against current CBDT/Income Tax Department notifications before relying on results, and add a new FY entry each Budget.
- Document extraction is regex/heuristic and tuned for common layouts; always user-verify extracted figures.
- This is an **informational tool, not tax or legal advice**. Keep the disclaimers visible.
- Security/compliance for handling financial documents (data retention, encryption at rest, deletion on request, India's DPDP Act obligations) needs your own review before real-world use.
