---
name: make-bot-ui
description: "Build a dashboard or controls that wake a bot through an authenticated webhook. Use for $make-bot-ui, including a private tailnet UI."
---

# Make a bot UI

Identify the action the user wants, the bot's supported webhook contract, a safe probe action, the authorized audience and the result that confirms completion. Check the provider's docs and actual connected tools. Distinguish a trigger being accepted from a job finishing.

1. Reuse an existing authorized receiver. If provisioning was requested and the integration supports it, configure the routine to accept only named actions and validated data. Treat received fields as untrusted. Never execute arbitrary user-supplied commands. If no endpoint exists, build a working local simulator and label it disconnected. Do not invent a URL or fake a wake.
2. Keep the receiver URL and sender key in server configuration or a secret store. Ask for the environment variable name, never the secret in chat. Do not show credentials in logs, pages, URLs or commits. If the provider requires an interactive credential step, say exactly which setting remains.
3. Build the smallest page for the requested actions. Have the page send same-origin JSON to a local backend. Validate origin, authorization, payload size, field types and the fixed action allowlist. The backend alone posts to the fixed trusted receiver using the provider's documented auth and a bounded timeout. Avoid automatic retries for side effects. Keep failure, pending and completed states distinct.
4. Bind locally by default. For requested tailnet access use an existing authenticated private route or a configured private interface with access controls. Verify access from the intended client and absence of public exposure. Never expose a development server publicly as a substitute.
5. Exercise a permitted no-op and an invalid action, verify the expected server behavior, and inspect browser requests for leaked credentials. Report the working page address, probe result and missing capabilities. Leave production actions untouched during tests.
