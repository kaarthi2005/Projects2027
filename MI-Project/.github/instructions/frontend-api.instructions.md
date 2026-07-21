---
description: "Use when editing LinguaAI frontend data access, API client code, backend fetches, or request/error handling."
applyTo: ["frontend/src/**/*.{ts,tsx}"]
---
# LinguaAI Frontend API Rules

- Centralize backend base URLs, headers, and fetch wrappers in one shared client or helper.
- Keep request and response types aligned with the backend contract and update them together.
- Normalize API errors into a consistent shape before they reach page components.
- Keep loading and retry behavior in the UI, but keep transport and parsing logic in the client layer.
- Prefer reusable helpers for authenticated requests instead of repeating token and header logic.
- Avoid hardcoding backend routes in many places when a shared endpoint map or helper will do.