---
description: "Use when editing LinguaAI frontend auth flows, including login, signup, token storage, and protected route behavior."
applyTo: ["frontend/src/app/login/page.tsx", "frontend/src/app/signup/page.tsx", "frontend/src/app/(dashboard)/**/*.tsx", "frontend/src/app/(admin)/**/*.tsx"]
---
# LinguaAI Frontend Auth Rules

- Replace simulated login and signup flows with real backend requests when the auth endpoints exist.
- Keep email/password submission aligned with the backend contract and preserve the backend field names.
- Store auth state in one predictable place and avoid scattering token handling across unrelated components.
- Treat dashboard and admin routes as protected surfaces that should verify auth before rendering sensitive content.
- Show clear loading, error, and redirect states during auth transitions.
- Keep auth UI changes small and separate from general visual redesigns unless the task requires both.