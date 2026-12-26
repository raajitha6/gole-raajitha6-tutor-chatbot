
const chatBox = document.getElementById("chatBox");
const chatForm = document.getElementById("chatForm");
const questionInput = document.getElementById("questionInput");
const sendButton = document.getElementById("sendButton");
const statusText = document.getElementById("status");

function addMessage(text, type) {
    const message = document.createElement("div");
    message.className = `message ${type}`;
    message.textContent = text;
    chatBox.appendChild(message);
    chatBox.scrollTop = chatBox.scrollHeight;
    return message;
}

function addSources(container, sources = []) {
    if (!sources.length) return;

    const section = document.createElement("div");
    section.className = "sources";

    const heading = document.createElement("strong");
    heading.textContent = "Sources";
    section.appendChild(heading);

    for (const url of [...new Set(sources)]) {
        try {
            const parsed = new URL(url);

            if (parsed.protocol !== "https:" ||
                parsed.hostname !== "www.esetu.in") {
                continue;
            }

            const link = document.createElement("a");
            link.href = parsed.href;
            link.textContent = parsed.href;
            link.target = "_blank";
            link.rel = "noopener noreferrer";

            section.appendChild(link);
        } catch {
            continue;
        }
    }

    container.appendChild(section);
}

chatForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const question = questionInput.value.trim();
    if (!question) return;

    addMessage(question, "user");

    questionInput.value = "";
    sendButton.disabled = true;
    statusText.textContent = "Thinking...";

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ question })
        });

        if (!response.ok) {
            throw new Error("The server could not process your request.");
        }

        const data = await response.json();

        const answer = addMessage(data.answer, "bot");
        addSources(answer, data.sources);

    } catch (error) {
        addMessage(error.message, "bot");
    } finally {
        sendButton.disabled = false;
        statusText.textContent = "";
        questionInput.focus();
    }
});
