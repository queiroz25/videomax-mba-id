# F01 — Landing Page

## 1. Technical Overview

**What:** Implementation of the public landing page at route `/`, including Next.js App Router project scaffolding (CSS Modules, TypeScript) and a `middleware.ts` file that intercepts requests to `/` and redirects authenticated users to `/library` before any HTML reaches the browser.

**Why:** As the first frontend deliverable in a greenfield project, this feature establishes the Next.js App Router folder structure, CSS Modules pattern, CSS design tokens, and the middleware-based auth guard that all subsequent frontend features inherit. The middleware redirect approach eliminates any flash of the landing page for already-authenticated users.

**Scope:**

Included:
- Next.js App Router project initialization with TypeScript and CSS Modules
- `src/middleware.ts` auth guard: reads session cookie on `/`, redirects to `/library` if present
- Root layout (`src/app/layout.tsx`) with global styles and CSS custom properties
- `src/app/page.tsx` — landing page Server Component
- `HeroSection` component (brand, tagline, Sign Up / Log In links)
- `FeatureHighlights` component (three feature cards)

Excluded:
- `/register` and `/login` page implementations (F02)
- `/library` page (F07)
- JWT signing and signature validation logic (F02)
- Any backend or database code

---

## 2. Architecture Impact

```mermaid
graph TD
    User -->|"GET /"| Middleware["src/middleware.ts"]
    Middleware -->|"cookie absent"| LandingPage["src/app/page.tsx"]
    Middleware -->|"cookie present"| LibraryRedirect["/library (redirect)"]
    LandingPage --> HeroSection["HeroSection"]
    LandingPage --> FeatureHighlights["FeatureHighlights"]
    HeroSection -->|"Sign Up click"| RegisterRoute["/register"]
    HeroSection -->|"Log In click"| LoginRoute["/login"]
```

---

## 3. Technical Decisions

| Decision | Chosen Approach | Alternative Considered | Trade-off |
|----------|----------------|----------------------|-----------|
| Frontend framework | Next.js App Router | Vite + React Router | File-based routing, built-in middleware, SSR/SSG support. Adds framework complexity in exchange for routing conventions and server capabilities all features will benefit from. |
| Styling | CSS Modules | Tailwind CSS | Scoped styles with zero runtime overhead, colocated with each component. More verbose than utility classes but no global naming conflicts and no build-time purge setup. |
| Auth redirect mechanism | Next.js `middleware.ts` | React Context + client fetch | Redirect runs on the edge before any HTML renders — no flash of landing content for authenticated users. Requires the session cookie to be readable by middleware (not `httpOnly`-only; full JWT validation is F02's responsibility). |
| UI components | Custom (no library) | Radix UI / shadcn/ui | Full control over markup and styles with zero external UI dependencies. Requires more implementation work per component. |

---

## 4. Component Overview

**Frontend:**

| File Path | New/Modified | Purpose | Key Responsibilities |
|-----------|--------------|---------|---------------------|
| `next.config.ts` | New | Next.js configuration | Minimal setup; enables TypeScript strict mode |
| `src/middleware.ts` | New | Route-level auth guard | Read session cookie on matched routes; redirect to `/library` if cookie is present; pass through if absent; matcher scoped to `/` only |
| `src/app/layout.tsx` | New | Root layout | HTML shell, `<head>` metadata, viewport tag, global CSS import |
| `src/app/globals.css` | New | Global styles | CSS reset, CSS custom properties: color palette, spacing scale, font families, border radii |
| `src/app/page.tsx` | New | Landing page Server Component | Compose `HeroSection` + `FeatureHighlights` inside `<main>`; no client-side auth logic (middleware handles redirect) |
| `src/app/page.module.css` | New | Landing page layout styles | Outer container max-width, section vertical spacing |
| `src/components/landing/HeroSection.tsx` | New | Hero section | Platform name "Video Max", tagline, Sign Up and Log In links using Next.js `<Link>` |
| `src/components/landing/HeroSection.module.css` | New | Hero styles | Typography sizing, CTA link styles, responsive layout, vertical rhythm |
| `src/components/landing/FeatureHighlights.tsx` | New | Feature cards section | Three static cards: "Upload Videos", "Auto Transcription", "Organize & Search" — each with icon placeholder, title, and one-line description |
| `src/components/landing/FeatureHighlights.module.css` | New | Feature cards styles | CSS Grid: 1 column on mobile, 3 columns on desktop; card border, padding, and typography |

---

## 5. API Contracts

Not applicable — F01 defines no API endpoints and makes no API calls. The auth redirect is handled entirely by `middleware.ts` reading the session cookie on the server before rendering.

---

## 6. Data Model

Not applicable — F01 introduces no database schema changes.

---

## 7. Testing Strategy

**Test Files:**

| Test File | Test Type | Target | Coverage Goal |
|-----------|-----------|--------|---------------|
| `src/app/page.test.tsx` | Unit (component) | `page.tsx` | 90% |
| `src/components/landing/HeroSection.test.tsx` | Unit (component) | `HeroSection` | 85% |
| `src/middleware.test.ts` | Unit | `middleware.ts` | 90% |

**Test Functions — `src/app/page.test.tsx`:**

| Test Function | Description | Assertions |
|---------------|-------------|------------|
| `renders_hero_and_highlights` | Renders `page.tsx` with React Testing Library | `HeroSection` and `FeatureHighlights` are present in the DOM |
| `renders_platform_name_on_page` | Renders `page.tsx` | Text "Video Max" is visible |

**Test Functions — `src/components/landing/HeroSection.test.tsx`:**

| Test Function | Description | Assertions |
|---------------|-------------|------------|
| `renders_platform_name` | Renders `HeroSection` in isolation | Heading "Video Max" is present |
| `renders_both_cta_links` | Renders `HeroSection` | Both "Sign Up" and "Log In" links are rendered |
| `sign_up_href_is_register` | Renders `HeroSection` | "Sign Up" link `href` equals `/register` |
| `login_href_is_login` | Renders `HeroSection` | "Log In" link `href` equals `/login` |

**Test Functions — `src/middleware.test.ts`:**

| Test Function | Description | Assertions |
|---------------|-------------|------------|
| `passes_through_without_session_cookie` | Invokes middleware with a request that has no session cookie | Returns `NextResponse.next()`; no redirect header present |
| `redirects_to_library_with_session_cookie` | Invokes middleware with session cookie present | Response is a redirect; `Location` header equals `/library` |
| `does_not_intercept_non_root_routes` | Invokes middleware on `/register` | Middleware `matcher` excludes the route; passes through without redirect |

---

## Assumptions

- Next.js App Router (`src/app/` directory) is used; Pages Router is not used in this project.
- Session cookie name is `session` (to be confirmed when F02 is implemented; middleware reads this name).
- The session cookie is readable by Next.js middleware (not exclusively `httpOnly` from the middleware's edge perspective). Full cookie security configuration (flags, domain, SameSite) is F02's responsibility.
- CSS custom properties defined in `globals.css` serve as the shared design token foundation for all features.
- Next.js `<Link>` component is used for all internal navigation in place of plain `<a>` tags.
- Jest is configured via the `next/jest` helper; `testEnvironment` is set to `jsdom`.
