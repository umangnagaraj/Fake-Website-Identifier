// Small client-side convenience: prevent accidental empty submissions.
document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("url-form");
    const input = document.getElementById("url");

    form.addEventListener("submit", (event) => {
        if (!input.value.trim()) {
            event.preventDefault();
            input.focus();
        }
    });
});
