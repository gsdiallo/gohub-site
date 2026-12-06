# GoHUB Virtual Executive Assistant — FAQ + AI

The Virtual Executive Assistant is a floating widget loaded on every page. She is shown full-body with a transparent background and switches pose with her state (standing, walking, writing, reading, answering, sitting). It always works in **FAQ mode**. If an AI endpoint is configured, it tries AI first and falls back to the FAQ.

## What is in the box

- `site/assets/js/assistant.js` — widget, bilingual FAQ, retrieval, AI call and fallback.
- `site/assets/img/assistant/` — full-body states: `standing.webp`, `walking.webp`, `writing.webp`, `reading.webp`, `answering.webp`, `sitting.webp` (transparent backgrounds).
- `assistant/server.mjs` — local preview server + `/api/chat` AI proxy.
- `netlify/functions/chat.mjs` — serverless AI proxy for Netlify.
- `netlify.toml` — publish `site`, functions in `netlify/functions`.

## Local preview

From `Mon Site GoHUB`:

```powershell
$env:PORT = "8100"
node assistant/server.mjs
```

Open `http://127.0.0.1:8100`. Without a key, the widget uses the FAQ; that is the normal state.

To test the AI path without a real key:

```powershell
$env:ASSISTANT_MOCK = "1"
node assistant/server.mjs
```

The mock returns a demonstration answer; it does not call a model.

## Enabling real AI

Set the environment variables where the function runs (Netlify UI → Site settings → Environment variables, or your shell for local):

| Variable | Required | Default |
|---|---|---|
| `OPENAI_API_KEY` | yes for AI | — |
| `OPENAI_MODEL` | no | `gpt-4o-mini` |
| `OPENAI_BASE_URL` | no | `https://api.openai.com/v1` |

Any OpenAI-compatible endpoint works (Azure OpenAI gateway, OpenRouter, a self-hosted gateway). The key is only read server-side; it is never sent to the browser.

Netlify deploy:

```powershell
cd "Mon Site GoHUB"
netlify deploy --prod
```

The widget tries `/api/chat` first, then `/.netlify/functions/chat`. On Netlify the second one is used.

## Guardrails

- System prompt restricts the model to GoHUB facts, forbids invented prices/clients/results and legal advice.
- History is capped at 8 messages; answers at ~420 tokens.
- No chat content is stored by the widget or the proxy.
- FAQ answers are deterministic and link to the relevant page.
- She dozes after 30 seconds without interaction (sitting, z z badge); any mouse movement, tap or click wakes her and opens her self-presentation. The rest delay is 30 s in production.
- If the API fails, is not configured, or times out, the FAQ answers instead.

## Updating the FAQ

Edit the `FAQ` array at the top of `site/assets/js/assistant.js`. Each entry has:

```js
{
  id: "services",
  kw: ["service", "services", "offre", "catalogue", "offer"],
  a: { fr: "…", en: "…" },
  links: {
    fr: [["services/index.html", "Voir les services"]],
    en: [["en/services.html", "See services"]]
  }
}
```

Keep one entry per intent; add keywords in both languages. The widget normalises accents and scores keyword overlap, so short French/English variants work.

## Notes

- The assistant images are confirmed for use by the client (generated with Gemini Notebook).
- For production, review the AI answers and add a rate limit at the edge if the traffic grows.
- The assistant is bilingual according to `<html lang="fr|en">`; the French pages and the English pages each get their own labels and links.
