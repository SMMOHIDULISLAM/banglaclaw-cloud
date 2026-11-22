const json = (statusCode, body) => ({
  statusCode,
  headers: {
    "content-type": "application/json; charset=utf-8",
    "cache-control": "no-store"
  },
  body: JSON.stringify(body)
});

export async function handler(event) {
  if (event.httpMethod !== "POST") return json(405, {error: "Method not allowed"});

  let payload;
  try {
    payload = JSON.parse(event.body || "{}");
  } catch {
    return json(400, {error: "Invalid JSON"});
  }

  const text = typeof payload.text === "string" ? payload.text.trim() : "";
  if (!text || text.length > 8000) {
    return json(400, {error: "Message must contain 1–8000 characters"});
  }

  const baseUrl = (process.env.BANGLACLAW_API_URL || "").replace(/\/$/, "");
  const apiKey = process.env.BANGLACLAW_API_KEY || "";
  if (!baseUrl) return json(503, {error: "BANGLACLAW_API_URL is not configured"});

  const headers = {"content-type": "application/json"};
  if (apiKey) headers.authorization = `Bearer ${apiKey}`;

  try {
    const upstream = await fetch(`${baseUrl}/v1/agents/run`, {
      method: "POST",
      headers,
      body: JSON.stringify({text}),
      signal: AbortSignal.timeout(55000)
    });

    const raw = await upstream.text();
    let data;
    try { data = JSON.parse(raw); } catch { data = {reply: raw}; }

    if (!upstream.ok) {
      console.error("BanglaClaw upstream error", upstream.status);
      return json(502, {error: "The BanglaClaw backend rejected the request"});
    }

    const reply = data.reply ?? data.output ?? data.message ?? data.data?.reply;
    return json(200, {reply: typeof reply === "string" ? reply : JSON.stringify(data)});
  } catch (error) {
    console.error("BanglaClaw proxy failure", error?.message);
    return json(502, {error: "Could not reach the BanglaClaw backend"});
  }
}
