const BASE_URL = "http://localhost:8000";

async function planTrip() {
  const query = document.getElementById("queryInput").value.trim();
  const btn = document.getElementById("planBtn");
  const loader = document.getElementById("loader");
  const resultBox = document.getElementById("result");

  if (!query) {
    showResult("<p class='error-msg'>Please enter a travel query.</p>");
    return;
  }

  btn.disabled = true;
  btn.textContent = "Planning...";
  loader.style.display = "block";
  resultBox.style.display = "none";
  resultBox.innerHTML = "";

  try {
    const response = await fetch(`${BASE_URL}/plan-trip`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ query }),
    });

    if (!response.ok) {
      const errorText = await response.text();
      throw new Error(`Server error ${response.status}: ${errorText}`);
    }

    const data = await response.json();
    console.log("Raw response:", data);

    const result = data.result;

    if (!result) {
      throw new Error("Empty response from server. Check FastAPI logs.");
    }

    // result could be object or string
    const parsed = typeof result === "string" ? tryParseJSON(result) : result;

    if (parsed) {
      resultBox.innerHTML = renderPlan(parsed);
    } else {
      // Fallback: plain text
      resultBox.innerHTML = `<pre>${result}</pre>`;
    }

    resultBox.style.display = "block";

  } catch (err) {
    resultBox.innerHTML = `<p class="error-msg">${err.message}</p>`;
    resultBox.style.display = "block";
    console.error(err);
  } finally {
    btn.disabled = false;
    btn.textContent = "Plan My Journey";
    loader.style.display = "none";
  }
}

function tryParseJSON(str) {
  try {
    // Strip markdown code fences if LLM added them
    const clean = str.replace(/```json|```/g, "").trim();
    return JSON.parse(clean);
  } catch {
    return null;
  }
}

function renderPlan(data) {
  let html = "";

  // Teaser
  if (data.teaser) {
    html += `<div class="teaser">${data.teaser}</div>`;
  }

  // Summary / culture
  if (data.summary) {
    html += `<div class="section"><h2>About the Destination</h2><p>${data.summary}</p></div>`;
  }

  // Day-by-day plan
  if (data.plan && Array.isArray(data.plan)) {
    html += `<div class="section"><h2>Day-by-Day Plan</h2>`;
    data.plan.forEach((day) => {
      html += `
        <div class="day-card">
          <h3>Day ${day.day}</h3>
          <p>${day.description || day.activities || day.places || JSON.stringify(day)}</p>
          ${day.budget || day.total_expenses ? `<span class="budget">Budget: ${day.budget ?? day.total_expenses}</span>` : ""}
        </div>`;
    });
    html += `</div>`;
  }

  // Budget summary
  if (data.budget_plan && Array.isArray(data.budget_plan)) {
    html += `<div class="section"><h2>Budget</h2>`;
    data.budget_plan.forEach((item) => {
      html += `
        <div class="budget-row">
          <span>Day ${item.day} — ${item.places}</span>
          <span class="budget">$${item.total_expenses}</span>
        </div>`;
    });
    html += `</div>`;
  }

  if (!html) {
    html = `<pre>${JSON.stringify(data, null, 2)}</pre>`;
  }

  return html;
}

function showResult(html) {
  const resultBox = document.getElementById("result");
  resultBox.innerHTML = html;
  resultBox.style.display = "block";
}

document.getElementById("queryInput").addEventListener("keydown", (e) => {
  if (e.key === "Enter" && e.ctrlKey) planTrip();
});