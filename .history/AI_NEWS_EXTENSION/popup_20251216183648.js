document.getElementById("askBtn").addEventListener("click", async () => {
  const question = document.getElementById("question").value;
  const answerBox = document.getElementById("answer");

  answerBox.innerText = "Thinking...";

  // Get article text from current tab
  chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
    chrome.scripting.executeScript(
      {
        target: { tabId: tabs[0].id },
        func: () => {
          const selected = window.getSelection().toString();
          return selected.length > 20 ? selected : document.body.innerText;
        }
      },
      async (results) => {
        const article = results[0].result;

        const response = await fetch("http://127.0.0.1:8000/ask", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            article: article,
            question: question
          })
        });

        const data = await response.json();
        answerBox.innerText = data.answer + "\n\n(" + data.source + ")";
      }
    );
  });
});
