# Architecture

CareerForge separates reusable career workflows from platform-specific adapters.

```text
User -> AI client or local runner -> CareerForge core -> approval gate -> external adapter
```

The core produces drafts, recommendations, and structured plans. Adapters may connect to services later, but no adapter may perform an external action without an approved action request.

## Modules

- `core/` shared behavior and action models
- `skills/` user-facing career workflows
- `adapters/` Claude, Codex, MCP, and future service adapters
- `docs/` public documentation

## Data boundary

Private resumes, profile data, tokens, and application information belong in the user's configured environment, never in Git history.
