# CareerForge

CareerForge is an open source AI career assistant for professional writing, networking, job search, applications, and interview preparation.

The first release is draft only. It helps users prepare work and keeps them in control of every action that would reach another person or service.

## Try it locally

```bash
python -m venv .venv
python -m pip install -e .
careerforge draft-post "What I learned from my latest project"
careerforge request publish_post --service linkedin --text "A draft post goes here"
```

The request remains blocked until the user approves it. Nothing is sent to LinkedIn by this release.

## Planned integrations

Claude Code, OpenAI Codex, MCP clients, LinkedIn, GitHub, job sources, email, and calendar tools.

See the documentation folder for the project status, architecture, approval rules, setup, and security guidance.
