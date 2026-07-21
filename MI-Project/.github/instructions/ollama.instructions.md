---
description: "Use when editing LinguaAI Ollama integration, AI analysis prompts, structured JSON parsing, or chatbot reply handling."
applyTo: ["backend/app/services/ollama.py", "backend/app/api/practice.py"]
---
# LinguaAI Ollama Rules

- Keep Ollama prompts explicit about the response shape, especially for analysis endpoints that must return JSON.
- Normalize and validate model output before returning it to the API caller.
- Treat parse failures as expected integration risks and provide safe fallback responses.
- Keep system prompts short, directive, and stable so the frontend gets predictable behavior.
- Avoid duplicating Ollama request logic across routes; centralize transport and parsing in the service layer.
- Preserve deterministic API fields for scores, feedback, rewritten text, and corrections so frontend consumers do not need to infer structure.
- Keep chat responses concise and tutor-like unless the route explicitly asks for longer content generation.