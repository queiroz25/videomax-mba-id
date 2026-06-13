# Implementation Plan: F01 — Landing Page

**Prerequisites:**
- Node.js 20+
- npm ou pnpm
- Next.js (`npx create-next-app@latest` — selecionar: App Router, TypeScript, CSS Modules, `src/` directory)
- Jest + React Testing Library:
  - `npm install -D jest jest-environment-jsdom @testing-library/react @testing-library/user-event @types/jest`
  - `next/jest` para configuração automática do Jest com Next.js

---

### Stage 1: Project Scaffolding

**1. Next.js Project Initialization** - Initialize the Next.js project with `create-next-app`, selecting App Router, TypeScript, and CSS Modules. Remove all boilerplate files (`page.tsx`, `page.module.css`, `globals.css` content) created by the initializer before writing feature code. Confirm the folder structure matches `src/app/` and `src/components/` as described in the spec.

**2. Jest Configuration** - Install Jest, `jest-environment-jsdom`, and React Testing Library. Configure Jest using the `next/jest` helper in `jest.config.ts`, set the test environment to `jsdom`, and add CSS Modules to the module name mapper so imports do not break in tests. Confirm tests run successfully with an empty test file.

---

### Stage 2: Auth Middleware

**3. Session Cookie Middleware** - Create `src/middleware.ts` to intercept requests matching `/`. Read the session cookie by its agreed name; if the cookie is present, return a redirect response to `/library`; otherwise, call `NextResponse.next()`. Set the `matcher` config so the middleware only applies to the root route and does not intercept `/register`, `/login`, or static assets. See the spec for the expected cookie name and test cases.

---

### Stage 3: Landing Page

**4. Root Layout and Global Styles** - Create `src/app/layout.tsx` as the root layout with the HTML shell, viewport metadata, and the import of `globals.css`. Define the project's CSS custom properties in `globals.css` — color palette, spacing scale, typography tokens — that all subsequent features will inherit. Keep the layout component minimal; no navigation bar is added here.

**5. HeroSection Component** - Build `src/components/landing/HeroSection.tsx` with the "Video Max" heading, tagline, and two navigation links ("Sign Up" → `/register`, "Log In" → `/login`) using Next.js `<Link>`. Style with `HeroSection.module.css`. The component is a Server Component with no props and no client-side interactivity.

**6. FeatureHighlights Component** - Build `src/components/landing/FeatureHighlights.tsx` as a responsive CSS Grid with three cards for the platform's core capabilities (upload, transcription, organization). Each card includes an icon placeholder, a short title, and a one-line description. Style the grid with `FeatureHighlights.module.css` using a single column on mobile and three columns on desktop.

**7. Landing Page Assembly** - Compose `src/app/page.tsx` by rendering `HeroSection` followed by `FeatureHighlights` inside a `<main>` element. The page is a Server Component with no auth logic — `middleware.ts` handles the redirect before this component renders. Verify all three acceptance criteria from the PRD are met: page renders without a session, links navigate correctly, and an authenticated user is redirected to `/library` by the middleware.
