# MCP Adapter Plan

The MCP adapter will expose CareerForge workflows as tools that compatible AI clients can use.

Read operations may include profile review, project analysis, job comparison, and draft creation.

Write operations must return an approval request first. The adapter may only complete the action after receiving a matching approval for the exact target and payload.
