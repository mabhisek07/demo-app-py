const form = document.getElementById("login");
const error = document.getElementById("error");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  error.textContent = "";
  try {
    const res = await fetch("/login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        username: document.getElementById("username").value,
        password: document.getElementById("password").value
      })
    });
    if (res.ok) return window.location.assign("/welcome");
    error.textContent = res.status === 401
      ? "Wrong username or password."
      : "Server error. Check the app logs.";
  } catch {
    error.textContent = "Cannot reach the server. Try again.";
  }
});
