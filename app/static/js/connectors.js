document.addEventListener("DOMContentLoaded", () => {
  const form = document.querySelector("#connector-form");
  if (!form) return;

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const data = Object.fromEntries(new FormData(form).entries());
    data.config = data.config ? JSON.parse(data.config || "{}") : {};

    const submitBtn = form.querySelector("button[type='submit']");
    submitBtn.disabled = true;
    submitBtn.textContent = "Creating...";

    try {
      const res = await fetch("/api/connectors", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data),
      });

      if (!res.ok) {
        throw new Error("Failed to create connector");
      }

      window.location.reload();
    } catch (err) {
      alert(err.message || "Error creating connector");
    } finally {
      submitBtn.disabled = false;
      submitBtn.textContent = "Create Connector";
    }
  });
});
