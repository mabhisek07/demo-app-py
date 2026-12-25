const form = document.getElementById("form");
const statusText = document.getElementById("status");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const res = await fetch("/api/entries", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name: form.querySelector("#name").value,
                           message: form.querySelector("#message").value })
  });
  statusText.textContent = res.ok ? "Saved!" : "Could not save";
  if (res.ok) form.reset();
});
