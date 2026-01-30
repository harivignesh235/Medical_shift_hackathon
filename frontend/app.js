const API_URL = "http://127.0.0.1:8000/insights";
console.log("JS loaded");

fetch("http://127.0.0.1:8000/insights")
    .then(res => res.json())
    .then(data => {
        console.log("INSIGHTS RESPONSE 👉", data);
    })
    .catch(err => console.error(err));



async function loadInsights() {
    const container = document.getElementById("insights-container");
    container.innerHTML = "";

    try {
        const res = await fetch(API_URL);
        const insights = await res.json();

        if (insights.length === 0) {
            container.innerHTML = "<p>No insights detected yet.</p>";
            return;
        }

        insights.forEach(insight => {
            const card = document.createElement("div");
            card.className = "card";

            card.innerHTML = `
        <span class="badge ${insight.impact}">${insight.impact} IMPACT</span>
        <h3>${insight.summary}</h3>
        <p>${insight.why_it_matters}</p>
        <div class="meta">
          Source: ${insight.source}<br/>
          ${new Date(insight.created_at).toLocaleString()}
        </div>
      `;

            container.appendChild(card);
        });

    } catch (err) {
        container.innerHTML = "<p>Error loading insights.</p>";
        console.error(err);
    }
}

loadInsights();
