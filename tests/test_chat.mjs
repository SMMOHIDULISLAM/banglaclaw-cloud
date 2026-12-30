import test from "node:test";
import assert from "node:assert/strict";
import {handler} from "../netlify/functions/chat.mjs";
const key="test-only-credential-not-real-123456789";
process.env.BANGLACLAW_CLIENT_TOKEN=key;
process.env.BANGLACLAW_API_KEY="mock-backend-only";
process.env.BANGLACLAW_API_URL="https://mock.invalid";
let forwarded=0;
globalThis.fetch=async (url,opts)=>{
  forwarded++; assert.equal(url,"https://mock.invalid/v1/agents/run");
  assert.equal(opts.headers.authorization,"Bearer mock-backend-only");
  assert.equal(opts.redirect,"error"); return new Response(JSON.stringify({reply:"ঠিক আছে"}));
};
const event=(body,auth="Bearer "+key)=>({httpMethod:"POST",headers:{authorization:auth},body});
test("missing/incorrect auth cannot reach backend",async()=>{
  assert.equal((await handler(event('{"text":"hello"}',"Bearer invalid"))).statusCode,401);
  assert.equal(forwarded,0);
});
test("null malformed and oversized input rejected",async()=>{
  for(const input of ["null","{","[]",JSON.stringify({text:"x".repeat(8001)})]) assert.equal((await handler(event(input))).statusCode,400);
  assert.equal(forwarded,0);
});
test("missing backend key fails closed",async()=>{
  delete process.env.BANGLACLAW_API_KEY;
  assert.equal((await handler(event('{"text":"hi"}'))).statusCode,503);
  process.env.BANGLACLAW_API_KEY="mock-backend-only";
});
test("authorized Unicode text with mock backend",async()=>{
  const r=await handler(event('{"text":"বাংলা"}'));
  assert.equal(r.statusCode,200); assert.equal(JSON.parse(r.body).reply,"ঠিক আছে"); assert.equal(forwarded,1);
});
