const form = document.getElementById("form");
const list = document.getElementById("list");

function show(entries) {
  list.replaceChildren(...entries.map(e => {
    const li = document.createElement("li");
    li.textContent = `${e.name}: ${e.message}`;
    return li;
  }));
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const res = await fetch("/api/entries", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name: form.querySelector("#name").value,
                           message: form.querySelector("#message").value })
  });
  if (!res.ok) return alert("Could not save");
  show(await res.json());
  form.reset();
});

fetch("/api/entries").then(r => r.json()).then(show);
