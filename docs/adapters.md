# Adapter Design

CareerForge uses adapters so the career workflows do not depend on one service.

The current adapter is called `DraftAdapter`. It only creates a request for review. It does not connect to LinkedIn, send a message, publish a post, or submit an application.

Future adapters must follow these rules:

1. Show the exact target and content.
2. Return an approval request before a write action.
3. Use OAuth or another secure sign in method.
4. Never store a user password.
5. Never change the approved content before sending it.
6. Record the result of every approved action.
