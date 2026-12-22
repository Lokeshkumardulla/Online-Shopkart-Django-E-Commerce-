document.querySelectorAll("main input:not([type=radio]):not([type=hidden]), main textarea").forEach(e => e.classList.add("form-control"));
document.querySelectorAll("main select").forEach(e => e.classList.add("form-select"));
document.querySelectorAll("form.once").forEach(f => f.addEventListener("submit", () => {
  f.querySelector("button").disabled = true;
}));
