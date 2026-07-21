---
description: "Use when editing LinguaAI frontend files under frontend/. Covers Next.js component boundaries, backend fetch integration, and UI data flow."
applyTo: "frontend/src/**/*.{ts,tsx}"
---
# LinguaAI Frontend Integration Guidelines

- Prefer server components for data loading when possible; use client components only for interactivity, animations, or browser APIs.
- Keep API URLs and environment-based configuration in one place instead of scattering fetch strings through the app.
- Replace mocked data and timeouts with real fetch calls to the FastAPI backend when the backend route exists.
- Handle loading, empty, and error states explicitly for all async views.
- Keep request and response types aligned with the backend schemas.
- Do not hardcode backend host details inside reusable UI components.
- Keep visual changes isolated from data-fetching changes unless the task requires both.