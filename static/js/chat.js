const chatOutput = document.getElementById("chatOutput");
const form = document.getElementById("chatForm");


const ws = new WebSocket("ws://192.168.10.4:8001/ws/chat/"); // URL do seu WebSocket

ws.onopen = () => console.log("Conectado ao WebSocket!");
ws.onerror = (error) => console.error("Erro no WebSocket:", error);

// Recebe mensagem do servidor
ws.onmessage = (event) => {
  const data = JSON.parse(event.data);

  if (!data.username || !data.message) return;

  const msgEl = document.createElement("div");
  msgEl.classList.add("message");

  msgEl.innerHTML = `<strong>${data.username}:</strong> ${data.message}`;

  chatOutput.appendChild(msgEl);
  chatOutput.scrollTop = chatOutput.scrollHeight;
};

// Envia mensagem
form.addEventListener("submit", (e) => {
  e.preventDefault();

  const nome = document.getElementById("nome").value;
  const mensagem = document.getElementById("mensagem").value;

  if (!mensagem.trim()) return;

  ws.send(JSON.stringify({ username: nome, message: mensagem }));
  document.getElementById("mensagem").value = "";
});
