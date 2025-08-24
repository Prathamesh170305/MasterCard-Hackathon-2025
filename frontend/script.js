const askBtn = document.getElementById("askBtn");
const questionInput = document.getElementById("question");
const answerDiv = document.getElementById("answer");

askBtn.addEventListener("click", async () => {
    const question = questionInput.value.trim();
    if (!question) return alert("Please type a question!");

    answerDiv.innerHTML = "<p>Loading...</p>";

    try {
        const response = await fetch("http://127.0.0.1:8000/api/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ question })
        });

        const data = await response.json();

        if (data.answer && data.answer.paragraphs) {
            answerDiv.innerHTML = ""; // clear loading text
            data.answer.paragraphs.forEach(paragraph => {
                const p = document.createElement("p");
                p.textContent = paragraph;
                answerDiv.appendChild(p);
            });
        } else {
            answerDiv.innerHTML = "<p>No answer returned.</p>";
        }

    } catch (error) {
        answerDiv.innerHTML = `<p>Error: ${error}</p>`;
    }
});
