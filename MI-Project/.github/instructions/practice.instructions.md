---
description: "Use when editing LinguaAI backend practice sessions, scores, feedback storage, or progress-related persistence logic."
applyTo: ["backend/app/api/practice.py", "backend/app/models.py", "backend/app/schemas.py"]
---
# LinguaAI Practice Rules

- Keep practice submissions mapped to a persisted PracticeSession record when the route is meant to save results.
- Store AI metrics and feedback in a structured, backend-friendly format that the frontend can read directly.
- Keep module_type and practice_id values stable so analytics and history views can group sessions consistently.
- Treat derived stats like leaderboard position, XP, and streak as computed from stored user and practice data.
- Avoid mixing transient AI analysis logic with persistence logic in the same route when a helper or service can own one concern.
- Keep practice schemas aligned with what the frontend needs to display session history and progress.