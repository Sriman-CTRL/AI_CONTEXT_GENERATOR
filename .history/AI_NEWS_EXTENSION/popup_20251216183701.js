document.getElementById("askBtn").addEventListener("click", async () => {
  const questionInput = document.getElementById("question");
  const answerEl = document.getElementById("answer");
  const sourceEl = document.getElementById("source");

  const question = questionInput.value.trim();

  // 1️⃣ REQUIRED: Question validation
  if (!question) {
    answerEl.innerText = "Please enter a question.";
    sourceEl.innerText = "";
    return;
  }

  // 2️⃣ UX: show loading state
  answerEl.innerText = "Thinking...";
  sourceEl.innerText = "";

  // 3️⃣ Get article text from current tab
  chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
    chrome.scripting.executeScript(
      {
        target: { tabId: tabs[0].id },
        func: () => {
          const selected = window.getSelection().toString();

          // Prefer selected text if user highlighted something meaningful
          if (selected && selected.length > 20) {
            return selected;
          }

          // Otherwise fallback to full article text
          return document.body.innerText;
        }
      },
      async (results) => {
        if (!results || !results[0] || !results[0].result) {
          answerEl.innerText = "Unable to read article content.";
          return;
        }

        const article = results[0].result;

        try {
          // 4️⃣ Call backend
          const response = await fetch("http://127.0.0.1:8000/ask", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
              article: article,
              question: question
            })
          });

          if (!response.ok) {
            throw new Error("Backend error");
          }

          const data = await response.json();

          // 5️⃣ Display answer cleanly
          answerEl.innerText = data.answer;
          sourceEl.innerText = data.source;

        } catch (err) {
          console.error(err);
          answerEl.innerText = "Error contacting backend.";
          sourceEl.innerText = "";
        }
      }
    );
  });
});
