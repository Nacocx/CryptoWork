const loginForm = document.querySelector("#loginForm");
const usernameInput = document.querySelector("#username");
const passwordInput = document.querySelector("#password");
const tokenBox = document.querySelector("#tokenBox");
const payloadBox = document.querySelector("#payloadBox");
const resultBox = document.querySelector("#resultBox");
const meButton = document.querySelector("#meButton");
const adminButton = document.querySelector("#adminButton");
const tamperButton = document.querySelector("#tamperButton");
const logoutButton = document.querySelector("#logoutButton");

function formatJson(value) {
  return JSON.stringify(value, null, 2);
}

function setResult(value) {
  resultBox.textContent = typeof value === "string" ? value : formatJson(value);
}

function loadToken() {
  const token = localStorage.getItem("jwt_token") || "";
  const payload = localStorage.getItem("jwt_payload") || "";
  tokenBox.value = token;
  payloadBox.textContent = payload || "尚未登录";
}

function saveSession(token, payload) {
  localStorage.setItem("jwt_token", token);
  localStorage.setItem("jwt_payload", formatJson(payload));
  loadToken();
}

async function requestJson(url, options = {}) {
  const response = await fetch(url, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      ...(options.headers || {}),
    },
  });
  const data = await response.json();
  return { status: response.status, data };
}

async function callProtected(url) {
  const token = tokenBox.value.trim();
  const { status, data } = await requestJson(url, {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });
  setResult({ status, ...data });
}

loginForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const { status, data } = await requestJson("/api/login", {
    method: "POST",
    body: JSON.stringify({
      username: usernameInput.value.trim(),
      password: passwordInput.value,
    }),
  });

  if (data.ok) {
    saveSession(data.token, data.payload);
  }
  setResult({ status, ...data });
});

document.querySelectorAll(".accounts button").forEach((button) => {
  button.addEventListener("click", () => {
    usernameInput.value = button.dataset.user;
    passwordInput.value = button.dataset.pass;
  });
});

meButton.addEventListener("click", () => callProtected("/api/me"));
adminButton.addEventListener("click", () => callProtected("/api/admin"));

tamperButton.addEventListener("click", () => {
  if (!tokenBox.value.trim()) {
    setResult("没有可篡改的 Token");
    return;
  }
  tokenBox.value = `${tokenBox.value.slice(0, -8)}tampered`;
  setResult("Token 已被篡改，再访问受保护接口会触发签名验证失败。");
});

logoutButton.addEventListener("click", () => {
  localStorage.removeItem("jwt_token");
  localStorage.removeItem("jwt_payload");
  loadToken();
  setResult("已退出，本地 Token 已清除。");
});

loadToken();
