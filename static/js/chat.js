const lista = document.querySelector("#mensagens");
const entrada = document.querySelector("#entrada");

function mostrar(autor, texto) {
    const div = document.createElement("div");
    div.className = "msg " + autor;
    div.textContent = texto; // textContent evita injeção de HTML
    lista.appendChild(div);
    lista.scrollTop = lista.scrollHeight;
}

document.querySelector("#formulario").addEventListener("submit", async (e) => {
    e.preventDefault();
    const mensagem = entrada.value.trim();
    if (!mensagem) return;
    mostrar("user", mensagem);
    entrada.value = "";
    try {
        const r = await fetch("/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ mensagem })
        });
        if (!r.ok) throw new Error();
        mostrar("bot", (await r.json()).resposta);
    } catch {
        mostrar("bot", "Erro ao falar com o servidor.");
    }
});

lista.scrollTop = lista.scrollHeight;

const contador = document.querySelector("#contador");

function atualizarContador() {
    contador.textContent = 200 - entrada.value.length;
}

entrada.addEventListener("input", atualizarContador);
document.querySelector("#formulario").addEventListener("submit", atualizarContador);

document.querySelector("#limpar").addEventListener("click", async () => {
    if (!confirm("Apagar toda a conversa?")) return;
    const r = await fetch("/limpar", { method: "POST" });
    if (r.ok) location.reload();
});