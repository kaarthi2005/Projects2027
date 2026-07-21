---
description: "Use when editing LinguaAI backend Python files under backend/. Covers FastAPI routing, SQLAlchemy models, auth, and Ollama integration."
applyTo: "backend/**/*.py"
---
# LinguaAI Backend Guidelines

- Keep routers thin; put database and AI logic in services or helpers.
- Prefer SQLite-compatible SQLAlchemy patterns unless the change explicitly targets PostgreSQL.
- Keep request and response schemas in sync with the API surface.
- Validate auth-protected routes with JWT dependencies instead of ad hoc checks.
- Return structured JSON from Ollama-facing endpoints whenever the caller needs deterministic parsing.
- Avoid touching frontend code from backend-focused edits unless the user explicitly asks for wiring.
- Keep changes small and localized; prefer the nearest file that owns the behavior.