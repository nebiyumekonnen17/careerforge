# Try CareerForge Locally

CareerForge can be tested without connecting LinkedIn or another outside service.

From the repository folder:

```bash
python -m venv .venv
python -m pip install -e .
careerforge draft-post "What I learned from my latest project"
careerforge request publish_post --service linkedin --text "A draft post goes here"
```

The second command prints an approval request. It does not publish anything. A future service adapter will only act after a user approves the exact request.
