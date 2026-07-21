---
description: "Use when editing LinguaAI frontend app shell, providers, session state, or protected route behavior."
applyTo: ["frontend/src/app/layout.tsx", "frontend/src/components/providers/**/*.tsx"]
---
# LinguaAI Frontend Session Rules

- Keep theme and session concerns in separate providers so auth state does not get mixed into visual state.
- Centralize session loading, token hydration, and logout behavior in one provider or hook instead of duplicating it in pages.
- Treat app-shell code as the right place to initialize auth-aware UI state for dashboards and nav elements.
- Avoid reading localStorage directly in many components; prefer a shared session abstraction.
- Make route protection decisions before rendering sensitive dashboard or admin content.
- Keep provider logic minimal and browser-safe so layout rendering stays predictable during hydration.