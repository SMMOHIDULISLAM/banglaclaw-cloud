import {createHash,timingSafeEqual} from "node:crypto";
const json = (statusCode, body) => ({
  statusCode, headers: {"content-type":"application/json; charset=utf-8","cache-control":"no-store"},
  body: JSON.stringify(body)
});
const digest = s => createHash("sha256").update(s).digest();
const MAX_REQUEST = 32768, MAX_REPLY = 262144;
export async function handler(event) {
  if (event.httpMethod !== "POST") return json(405,{error:"Method not allowed"});
  const secret = process.env.BANGLACLAW_CLIENT_TOKEN || "";
  const apiKey = process.env.BANGLACLAW_API_KEY || "";
  if (secret.length < 32 || !apiKey || secret === apiKey)
    return json(503,{error:"Chat authentication is not configured"});
  const headers = Object.fromEntries(Object.entries(event.headers || {}).map(([k,v])=>[k.toLowerCase(),v]));
  const auth = headers.authorization;
  if (typeof auth !== "string" || auth.length > 1024 || !auth.startsWith("Bearer ") ||
      !timingSafeEqual(digest(auth.slice(7)),digest(secret)))
    return json(401,{error:"Valid workspace access token required"});
  if (event.isBase64Encoded || typeof event.body !== "string" || Buffer.byteLength(event.body)>MAX_REQUEST)
    return json(400,{error:"Invalid or oversized request"});
  let payload;
  try { payload=JSON.parse(event.body); } catch {return json(400,{error:"Invalid JSON"});}
  const text = payload && typeof payload === "object" && !Array.isArray(payload) && typeof payload.text === "string" ? payload.text.trim() : "";
  if (!text || text.length>8000) return json(400,{error:"Message must contain 1–8000 characters"});
  let url;
  try {
    url=new URL(process.env.BANGLACLAW_API_URL || "");
    if(url.protocol!=="https:" || url.username || url.password || url.search || url.hash) throw Error();
  } catch { return json(503,{error:"HTTPS backend URL required"});}
  try {
    const upstream=await fetch(url.href.replace(/\/$/,"")+"/v1/agents/run",{
      method:"POST",headers:{"content-type":"application/json",authorization:"Bearer "+apiKey},
      body:JSON.stringify({text}),signal:AbortSignal.timeout(55000),redirect:"error"
    });
    if (!upstream.ok) return json(502,{error:"The BanglaClaw backend rejected the request"});
    if (!upstream.body) return json(502,{error:"Missing upstream response"});
    const reader=upstream.body.getReader(), decoder=new TextDecoder(); let raw="",bytes=0;
    for (;;) {
      const {value,done}=await reader.read(); if(done)break;
      bytes+=value.byteLength;
      if(bytes>MAX_REPLY){await reader.cancel();return json(502,{error:"Upstream response too large"});}
      raw+=decoder.decode(value,{stream:true});
    }
    raw+=decoder.decode();
    let data;
    try {data=JSON.parse(raw);} catch {return json(502,{error:"Invalid upstream response"});}
    const reply=data?.reply ?? data?.output ?? data?.message ?? data?.data?.reply;
    if(typeof reply!=="string") return json(502,{error:"Invalid upstream reply"});
    return json(200,{reply});
  } catch {return json(502,{error:"Could not reach the BanglaClaw backend"});}
}
