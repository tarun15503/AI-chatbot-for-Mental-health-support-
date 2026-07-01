const form = document.querySelector("#chat-form");
const input = document.querySelector("#message-input");
const messages = document.querySelector("#messages");
const sendButton = document.querySelector("#send-button");
const statusPill = document.querySelector("#status-pill");
const resourceBox = document.querySelector("#resource-box");
const resourceList = document.querySelector("#resource-list");

let sessionId = localStorage.getItem("mindcare_session_id");

function addMessage(text, sender, riskLevel = "low") {
  const article = document.createElement("article");
  article.className = `message ${sender}`;
  if (riskLevel === "crisis") {
    article.classList.add("crisis");
  }

  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.textContent = text;
  article.appendChild(bubble);
  messages.appendChild(article);
  messages.scrollTop = messages.scrollHeight;
}

function setResources(resources) {
  resourceList.innerHTML = "";
  if (!resources || resources.length === 0) {
    resourceBox.hidden = true;
    return;
  }

  resources.forEach((resource) => {
    const item = document.createElement("li");
    const link = document.createElement("a");
    link.href = resource.url;
    link.target = "_blank";
    link.rel = "noreferrer";
    link.textContent = resource.label;
    item.appendChild(link);
    resourceList.appendChild(item);
  });

  resourceBox.hidden = false;
}

async function sendMessage(message) {
  sendButton.disabled = true;
  addMessage(message, "user");

  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message, session_id: sessionId }),
    });

    const data = await response.json();
    sessionId = data.session_id;
    localStorage.setItem("mindcare_session_id", sessionId);

    addMessage(data.reply, "bot", data.risk_level);
    setResources(data.resources);
  } catch (error) {
    addMessage("I could not reach the server. Please check that Flask is running and try again.", "bot");
  } finally {
    sendButton.disabled = false;
    input.focus();
  }
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const message = input.value.trim();
  if (!message) {
    return;
  }
  input.value = "";
  await sendMessage(message);
});

document.querySelectorAll(".tool-button").forEach((button) => {
  button.addEventListener("click", () => {
    input.value = button.dataset.prompt;
    input.focus();
  });
});

fetch("/api/health")
  .then((response) => response.json())
  .then((data) => {
    statusPill.textContent = data.model_ready ? "Model ready" : "Scripted mode";
    statusPill.classList.add("ready");
  })
  .catch(() => {
    statusPill.textContent = "Offline";
  });
