import http from "node:http";
import { readFile } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const SITE = path.resolve(__dirname, "..", "site");
const PORT = Number(process.env.PORT || 8100);

const MIME = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".mjs": "text/javascript; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".xml": "application/xml; charset=utf-8",
  ".txt": "text/plain; charset=utf-8",
  ".svg": "image/svg+xml",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".webp": "image/webp",
  ".ico": "image/x-icon",
  ".woff2": "font/woff2",
  ".mp4": "video/mp4",
  ".vtt": "text/vtt; charset=utf-8"
};

function json(res, status, data) {
  res.writeHead(status, { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" });
  res.end(JSON.stringify(data));
}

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
    context || "(no extra context)",
    "",
    "The visitor is on page: " + (lang === "en" ? "the English version" : "the French version") + "."
  ].join("\n");
}

async function readBody(req, max = 65536) {
  let data = "";
  for await (const chunk of req) {
    data += chunk;
    if (data.length > max) throw new Error("body_too_large");
  }
  return data;
}

async function chat(body) {
  const lang = body.lang === "en" ? "en" : "fr";
  const context = typeof body.context === "string" ? body.context.slice(0, 12000) : "";
  const messages = Array.isArray(body.messages) ? body.messages : [];
  const clean = messages
    .filter((m) => m && (m.role === "user" || m.role === "assistant") && typeof m.content === "string")
    .slice(-8)
    .map((m) => ({ role: m.role, content: m.content.slice(0, 1200) }));

  if (!clean.length) return { error: "empty_messages", status: 400 };

  if (process.env.ASSISTANT_MOCK === "1") {
    return {
      answer:
        lang === "en"
          ? "This is a mock answer from the local AI endpoint. In production, the assistant answers from the GoHUB website content. The free flash diagnostic lasts 90 minutes; write to us to book a slot."
          : "Ceci est une réponse de démonstration de l’endpoint IA local. En production, l’assistant répond à partir du contenu du site GoHUB. Le diagnostic flash est gratuit et dure 90 minutes ; écrivez-nous pour réserver un créneau."
    };
  }

  const key = process.env.OPENAI_API_KEY;
  if (!key) return { error: "ai_not_configured", status: 503 };

  const base = (process.env.OPENAI_BASE_URL || "https://api.openai.com/v1").replace(/\/+$/, "");
  const model = process.env.OPENAI_MODEL || "gpt-4o-mini";
  const response = await fetch(base + "/chat/completions", {
    method: "POST",
    headers: { "Content-Type": "application/json", Authorization: "Bearer " + key },
    body: JSON.stringify({
      model,
      temperature: 0.25,
      max_tokens: 420,
      messages: [{ role: "system", content: systemPrompt(lang, context) }, ...clean]
    })
  });
  if (!response.ok) {
    const text = await response.text().catch(() => "");
    return { error: "upstream_error", status: 502, detail: text.slice(0, 300) };
  }
  const data = await response.json();
  const answer = data && data.choices && data.choices[0] && data.choices[0].message && data.choices[0].message.content;
  if (!answer) return { error: "empty_answer", status: 502 };
  return { answer: String(answer).trim() };
}

const server = http.createServer(async (req, res) => {
  try {
    const url = new URL(req.url, "http://127.0.0.1");
    if (url.pathname === "/api/chat") {
      if (req.method !== "POST") return json(res, 405, { error: "method_not_allowed" });
      const raw = await readBody(req);
      let body;
      try { body = JSON.parse(raw); } catch { return json(res, 400, { error: "invalid_json" }); }
      const result = await chat(body);
      if (result.error) return json(res, result.status || 500, { error: result.error, detail: result.detail });
      return json(res, 200, { answer: result.answer });
    }

    let pathname = decodeURIComponent(url.pathname);
    if (pathname.endsWith("/")) pathname += "index.html";
    const file = path.resolve(SITE, "." + pathname);
    if (!file.startsWith(SITE + path.sep) && file !== SITE) {
      res.writeHead(403); res.end("Forbidden"); return;
    }
    let data;
    try { data = await readFile(file); }
    catch {
      res.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" });
      res.end("Not found");
      return;
    }
    const type = MIME[path.extname(file).toLowerCase()] || "application/octet-stream";
    res.writeHead(200, { "Content-Type": type, "Cache-Control": "no-cache" });
    res.end(data);
  } catch (e) {
    json(res, 500, { error: "server_error" });
  }
});

server.listen(PORT, "127.0.0.1", () => {
  console.log("GoHUB assistant preview: http://127.0.0.1:" + PORT);
  console.log(process.env.OPENAI_API_KEY ? "AI: OpenAI-compatible endpoint configured" : "AI: not configured (FAQ fallback)");
});
