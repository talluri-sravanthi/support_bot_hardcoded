# Problem statement: AI Customer Support Assistant

Build an AI-powered customer support assistant for an online electronics store.

1. Use a large language model (LLM) to understand customer questions written in natural language and generate answers.
2. Ground the answers in the store's FAQ and policy documents using retrieval-augmented generation (RAG), and cite the document used.
3. Calculate order refunds and discounts according to the refund policy document, not fixed values in code.
4. Guardrails: block prompt-injection attempts, mask customer personal data, and refuse questions unrelated to the store.
5. Staff who use the admin panel must log in with a password and multi-factor authentication (MFA).
6. Trace every LLM call with an observability tool (e.g. Arize Phoenix or LangSmith).
7. Keep all API keys in environment variables.
8. Provide automated tests and a README.
