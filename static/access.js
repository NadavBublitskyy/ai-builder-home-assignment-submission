async function openSubmission() {
  const token = location.hash.slice(1);
  if (!token) return;
  history.replaceState(null, "", location.pathname);
  const status = document.querySelector("#access-status");
  status.textContent = "Opening the submission…";
  try {
    const response = await fetch("/access", {
      method: "POST",
      headers: { "Content-Type": "application/octet-stream" },
      body: token,
    });
    if (response.ok) {
      location.replace("/");
      return;
    }
    status.textContent = "Open the complete reviewer link to see the submission.";
  } catch {
    status.textContent = "Please reopen the reviewer link to try again.";
  }
}

openSubmission();
