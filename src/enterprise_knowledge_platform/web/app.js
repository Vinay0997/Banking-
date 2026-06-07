const state = {
  busy: false,
};

const elements = {
  healthDot: document.querySelector("#health-dot"),
  healthText: document.querySelector("#health-text"),
  ingestButton: document.querySelector("#ingest-button"),
  askSubmit: document.querySelector("#ask-submit"),
  workflowSubmit: document.querySelector("#workflow-submit"),
  clearButton: document.querySelector("#clear-button"),
  questionInput: document.querySelector("#question-input"),
  answerTitle: document.querySelector("#answer-title"),
  answerOutput: document.querySelector("#answer-output"),
  intentBadge: document.querySelector("#intent-badge"),
  nextAction: document.querySelector("#next-action"),
  humanReview: document.querySelector("#human-review"),
  automationNotes: document.querySelector("#automation-notes"),
  sourcesOutput: document.querySelector("#sources-output"),
  toast: document.querySelector("#toast"),
};

function setBusy(isBusy) {
  state.busy = isBusy;
  elements.ingestButton.disabled = isBusy;
  elements.askSubmit.disabled = isBusy;
  elements.workflowSubmit.disabled = isBusy;
}

function showToast(message) {
  elements.toast.textContent = message;
  elements.toast.classList.add("visible");
  window.setTimeout(() => elements.toast.classList.remove("visible"), 3600);
}

function normalizeError(error) {
  if (error && error.message) {
    return error.message;
  }
  return "The request failed. Check API key, quota, ingestion status, and server logs.";
}

async function apiRequest(path, options = {}) {
  const response = await fetch(path, {
    headers: {
      "Content-Type": "application/json",
    },
    ...options,
  });

  const text = await response.text();
  let payload = {};
  if (text) {
    try {
      payload = JSON.parse(text);
    } catch {
      payload = { detail: text };
    }
  }

  if (!response.ok) {
    const detail = payload.detail || payload.message || response.statusText;
    throw new Error(typeof detail === "string" ? detail : JSON.stringify(detail));
  }
  return payload;
}

async function checkHealth() {
  try {
    const payload = await apiRequest("/health");
    let config = null;
    try {
      config = await apiRequest("/config");
    } catch {
      config = null;
    }
    elements.healthDot.classList.add("ok");
    elements.healthDot.classList.remove("error");
    const provider = config?.provider ? ` · ${config.provider}` : "";
    elements.healthText.textContent = payload.status === "ok" ? `API online${provider}` : "API reachable";
  } catch (error) {
    elements.healthDot.classList.add("error");
    elements.healthDot.classList.remove("ok");
    elements.healthText.textContent = "API offline";
  }
}

function renderSources(sources = []) {
  if (!sources.length) {
    elements.sourcesOutput.innerHTML = '<div class="source-empty">No sources returned.</div>';
    return;
  }

  elements.sourcesOutput.innerHTML = sources
    .map(
      (source) => `
        <article class="source-item">
          <strong>${escapeHtml(source.source_name || "unknown")}</strong>
          <span>Type: ${escapeHtml(source.source_type || "unknown")} | Chunk: ${escapeHtml(String(source.chunk_index ?? "?"))}</span>
        </article>
      `
    )
    .join("");
}

function renderNotes(notes = []) {
  if (!notes.length) {
    elements.automationNotes.innerHTML = "<li>No automation notes returned.</li>";
    return;
  }
  elements.automationNotes.innerHTML = notes
    .map((note) => `<li>${escapeHtml(note)}</li>`)
    .join("");
}

function escapeHtml(value) {
  return value
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

async function runIngestion() {
  setBusy(true);
  showToast("Ingestion started. This may take a moment.");
  try {
    const payload = await apiRequest("/ingest", { method: "POST" });
    showToast(`Indexed ${payload.chunks_indexed ?? 0} chunks into ${payload.collection_name ?? "ChromaDB"}.`);
  } catch (error) {
    showToast(normalizeError(error));
  } finally {
    setBusy(false);
  }
}

async function runWorkflow() {
  const question = elements.questionInput.value.trim();
  if (question.length < 3) {
    showToast("Enter a banking question first.");
    elements.questionInput.focus();
    return;
  }

  setBusy(true);
  elements.answerTitle.textContent = "Running retrieval and workflow";
  elements.answerOutput.textContent = "Retrieving evidence, generating grounded answer, and checking review controls...";
  elements.intentBadge.textContent = "Running";
  elements.intentBadge.classList.remove("ok");

  try {
    const payload = await apiRequest("/workflow", {
      method: "POST",
      body: JSON.stringify({ question }),
    });

    const answer = payload.answer || {};
    elements.answerTitle.textContent = "Grounded response";
    elements.answerOutput.textContent = answer.answer || "No answer text returned.";
    elements.intentBadge.textContent = payload.intent || "general";
    elements.intentBadge.classList.add("ok");
    elements.nextAction.textContent = payload.next_action || "No next action returned.";
    elements.humanReview.textContent = answer.human_review_required
      ? "Yes. Route to the accountable banking control owner."
      : "No high-risk review flag returned by the prototype.";
    renderNotes(payload.automation_notes || []);
    renderSources(answer.sources || []);
  } catch (error) {
    elements.answerTitle.textContent = "Request failed";
    elements.answerOutput.textContent = normalizeError(error);
    elements.intentBadge.textContent = "Error";
    elements.intentBadge.classList.remove("ok");
    showToast(normalizeError(error));
  } finally {
    setBusy(false);
  }
}

async function runAskOnly() {
  const question = elements.questionInput.value.trim();
  if (question.length < 3) {
    showToast("Enter a banking question first.");
    elements.questionInput.focus();
    return;
  }

  setBusy(true);
  elements.answerTitle.textContent = "Running retrieval";
  elements.answerOutput.textContent = "Retrieving evidence and generating a grounded answer...";
  elements.intentBadge.textContent = "Ask only";
  elements.intentBadge.classList.remove("ok");

  try {
    const payload = await apiRequest("/ask", {
      method: "POST",
      body: JSON.stringify({ question }),
    });

    elements.answerTitle.textContent = "Grounded response";
    elements.answerOutput.textContent = payload.answer || "No answer text returned.";
    elements.intentBadge.textContent = "RAG answer";
    elements.intentBadge.classList.add("ok");
    elements.nextAction.textContent = "Direct answer only. Run workflow for routing and automation guidance.";
    elements.humanReview.textContent = payload.human_review_required
      ? "Yes. Route to the accountable banking control owner."
      : "No high-risk review flag returned by the prototype.";
    renderNotes(["Direct RAG response generated.", "Run workflow to classify intent and recommend the next operational step."]);
    renderSources(payload.sources || []);
  } catch (error) {
    elements.answerTitle.textContent = "Request failed";
    elements.answerOutput.textContent = normalizeError(error);
    elements.intentBadge.textContent = "Error";
    elements.intentBadge.classList.remove("ok");
    showToast(normalizeError(error));
  } finally {
    setBusy(false);
  }
}

function clearWorkspace() {
  elements.questionInput.value = "";
  elements.answerTitle.textContent = "Ready for a grounded answer";
  elements.answerOutput.textContent =
    "Ask a question, then run the workflow. The answer will cite retrieved banking knowledge and flag human review when required.";
  elements.intentBadge.textContent = "No run yet";
  elements.intentBadge.classList.remove("ok");
  elements.nextAction.textContent = "No workflow recommendation yet.";
  elements.humanReview.textContent = "Pending.";
  elements.automationNotes.innerHTML = "<li>Run a workflow to see controls.</li>";
  elements.sourcesOutput.innerHTML = '<div class="source-empty">Sources will appear after a workflow run.</div>';
}

document.querySelectorAll("[data-example]").forEach((button) => {
  button.addEventListener("click", () => {
    elements.questionInput.value = button.dataset.example;
    elements.questionInput.focus();
  });
});

elements.ingestButton.addEventListener("click", runIngestion);
elements.askSubmit.addEventListener("click", runAskOnly);
elements.workflowSubmit.addEventListener("click", runWorkflow);
elements.clearButton.addEventListener("click", clearWorkspace);
elements.questionInput.addEventListener("keydown", (event) => {
  if ((event.ctrlKey || event.metaKey) && event.key === "Enter") {
    runWorkflow();
  }
});

checkHealth();
