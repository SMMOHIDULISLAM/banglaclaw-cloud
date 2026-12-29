const form = document.querySelector("#chat-form");
const prompt = document.querySelector("#prompt");
const messages = document.querySelector("#messages");
const status = document.querySelector("#status");
const button = form.querySelector("button");
const token = document.createElement("input");
token.type = "password";
token.autocomplete = "off";
token.placeholder = "Workspace access token";
token.setAttribute("aria-label", "Workspace access token");
token.required = true;
token.style.cssText = "flex:1 1 100%;min-width:0;padding:10px;border-radius:8px;border:1px solid #34516f;background:#0c1d31;color:white";
form.style.flexWrap = "wrap";
form.prepend(token);

function addMessage(text, kind) {
  const item = document.createElement("article");
  item.className = "message " + kind;
  item.textContent = text;
  messages.append(item);
  messages.scrollTop = messages.scrollHeight;
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const text = prompt.value.trim();
  if (!text) return;

  addMessage(text, "user");
  prompt.value = "";
  button.disabled = true;
  status.textContent = "Thinking…";

  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: {"content-type": "application/json", authorization: "Bearer " + token.value},
      body: JSON.stringify({text})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Request failed");
    addMessage(data.reply || "No reply was returned.", "assistant");
    status.textContent = "Ready";
  } catch (error) {
    addMessage(error.message, "assistant error");
    status.textContent = "Error";
  } finally {
    button.disabled = false;
    prompt.focus();
  }
});
