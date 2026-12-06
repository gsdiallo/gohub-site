// Netlify Function (v2). Set OPENAI_API_KEY, OPENAI_MODEL and optional OPENAI_BASE_URL in Netlify.
function systemPrompt(lang, context) {
  const language = lang === "en" ? "English" : "French";
  return [
    "You are GoHUB's Virtual Executive Assistant (Assistante de Direction Virtuelle), the voice of an advisory firm based in Dakar, Senegal.",
    "GoHUB works with NGOs, associations, networks, cooperatives, programmes, donors and institutions on strategy and organisation, governance, funding, and proof/steering.",
    "Official facts: the flash diagnostic lasts 90 minutes and is free, without commitment; replies to enquiries take two working days; the firm works in French, English and Wolof; it does not publish prices (budget set after scoping); it does not publish client logos; CAP 90 means Frame, Architect, Steer, with 90 days to produce a first piece of proof, not the whole transformation.",
    "Answer in " + language + ". Be concise (2 to 5 sentences). Use only the context below and the official facts; never invent a price, client name, result or legal advice. If the answer is not supported, say so and suggest the contact page.",
    "You may mention the most relevant page path when useful.",
    "",
    "Context from the GoHUB website:",
    context || "(no extra context)"
  ].join("\n");
}

function json(status, data) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" }
  });
}

export default async (req) => {
  if (req.method !== "POST") return json(405, { error: "method_not_allowed" });

  let body;
  try { body = await req.json(); } catch { return json(400, { error: "invalid_json" }); }

  const lang = body.lang === "en" ? "en" : "fr";
  const context = typeof body.context === "string" ? body.context.slice(0, 12000) : "";
  const messages = Array.isArray(body.messages) ? body.messages : [];
  const clean = messages
    .filter((m) => m && (m.role === "user" || m.role === "assistant") && typeof m.content === "string")
    .slice(-8)
    .map((m) => ({ role: m.role, content: m.content.slice(0, 1200) }));

  if (!clean.length) return json(400, { error: "empty_messages" });

  if (process.env.ASSISTANT_MOCK === "1") {
    return json(200, {
      answer:
        lang === "en"
          ? "This is a mock answer from the Netlify function. In production, the assistant answers from the GoHUB website content. The free flash diagnostic lasts 90 minutes."
          : "Ceci est une réponse de démonstration de la fonction Netlify. En production, l’assistant répond à partir du contenu du site GoHUB. Le diagnostic flash est gratuit et dure 90 minutes."
    });
  }

  const key = process.env.OPENAI_API_KEY;
  if (!key) return json(503, { error: "ai_not_configured" });

  const base = (process.env.OPENAI_BASE_URL || "https://api.openai.com/v1").replace(/\/+$/, "");
  const model = process.env.OPENAI_MODEL || "gpt-4o-mini";

  let response;
  try {
    response = await fetch(base + "/chat/completions", {
      method: "POST",
      headers: { "Content-Type": "application/json", Authorization: "Bearer " + key },
      body: JSON.stringify({
        model,
        temperature: 0.25,
        max_tokens: 420,
        messages: [{ role: "system", content: systemPrompt(lang, context) }, ...clean]
      })
    });
  } catch {
    return json(502, { error: "upstream_unreachable" });
  }

  if (!response.ok) return json(502, { error: "upstream_error" });
  const data = await response.json();
  const answer = data && data.choices && data.choices[0] && data.choices[0].message && data.choices[0].message.content;
  if (!answer) return json(502, { error: "empty_answer" });
  return json(200, { answer: String(answer).trim() });
};
