document.querySelector(".aichat").addEventListener("click", async (event) => {
  const button = event.target.closest("button");
  if (!button) return;
  if (button.hasAttribute("data-copy")) {
    try {
      await navigator.clipboard.writeText(button.dataset.copy);
      button.textContent = "Copied";
    } catch {
      button.textContent = "Select text to copy";
    }
    setTimeout(() => { button.textContent = "Copy"; }, 1200);
    return;
  }
  const frame = button.closest(".aichat-card").querySelector("iframe");
  if (button.hasAttribute("data-collapse")) {
    frame.hidden = !frame.hidden;
    button.textContent = frame.hidden ? "Expand" : "Collapse";
    button.setAttribute("aria-expanded", String(!frame.hidden));
    return;
  }
  const expanded = frame.getAttribute("height") !== "640";
  frame.setAttribute("height", expanded ? "640" : button.dataset.height);
  button.textContent = expanded ? "Show full page" : "Shrink";
});
