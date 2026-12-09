
const API_URL = "http://127.0.0.1:8000";

const chatForm = document.getElementById("chatForm");
const questionInput = document.getElementById("question");
const messages = document.getElementById("messages");
const languageSelect = document.getElementById("language");
const sendButton = document.getElementById("send");
const newChatButton = document.getElementById("newChat");

function addMessage(text, type, sources = []) {

    const welcome = document.getElementById("welcome");
    if (welcome) welcome.remove();

    const row = document.createElement("div");
    row.className = "message-row";

    const avatar = document.createElement("div");
    avatar.className = "message-avatar";
    avatar.textContent = type === "user" ? "👤" : "✦";

    const content = document.createElement("div");
    content.className = "message-content " +
        (type === "user" ? "user-message" : "bot-message");

    content.textContent = text;

    row.appendChild(avatar);
    row.appendChild(content);

    messages.appendChild(row);

    if (sources && sources.length > 0) {
        const source = document.createElement("div");
        source.className = "source-info";

        source.textContent = "Sources: " + sources.map(item => {
            if (typeof item === "string") return item;
            return item.filename || item.source || "Department document";
        }).join(", ");

        content.appendChild(source);
    }

    messages.scrollTop = messages.scrollHeight;
    return row;
}

chatForm.addEventListener("submit", async function(event) {

    event.preventDefault();

    const question = questionInput.value.trim();

    if (!question) return;

    addMessage(question, "user");

    questionInput.value = "";
    questionInput.style.height = "auto";

    sendButton.disabled = true;

    const loadingRow = document.createElement("div");
    loadingRow.className = "message-row";

    const loading = document.createElement("div");
    loading.className = "loading";
    loading.textContent = "✦ SJC SmartBot is thinking...";

    loadingRow.appendChild(loading);
    messages.appendChild(loadingRow);

    messages.scrollTop = messages.scrollHeight;

    try {

        const response = await fetch(`${API_URL}/chat`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question,
                language: languageSelect.value
            })
        });

        if (!response.ok) {
            throw new Error("Server error: " + response.status);
        }

        const data = await response.json();

        loadingRow.remove();

        addMessage(
            data.answer || "Sorry, I couldn't find an answer.",
            "bot",
            data.sources || []
        );

    } catch (error) {

        loadingRow.remove();

        addMessage(
            "Unable to connect to the SmartBot server. Please make sure the Python backend is running.",
            "bot"
        );

        console.error(error);

    } finally {

        sendButton.disabled = false;
        questionInput.focus();

    }

});

// SUGGESTED QUESTIONS

document.querySelectorAll(".suggestion").forEach(button => {

    button.addEventListener("click", function() {

        const title = this.querySelector("strong").textContent;

        const questions = {
            "Faculty Information": "Tell me about the department faculty.",
            "Academic Information": "What programmes and syllabus are available?",
            "Department History": "Tell me about the department history.",
            "Activities & Achievements": "Tell me about department activities and achievements."
        };

        questionInput.value = questions[title] || title;
        chatForm.requestSubmit();

    });

});

// NEW CHAT

newChatButton.addEventListener("click", function() {

    messages.innerHTML = `
        <div class="welcome" id="welcome">
            <div class="welcome-icon">✦</div>
            <span class="welcome-label">WELCOME TO SJC SMARTBOT</span>
            <h1>How can I help you today?</h1>
            <p>Ask questions about the Computer Science Department.</p>
        </div>
    `;

    questionInput.value = "";

});

// MOBILE SIDEBAR

document.getElementById("menuBtn").addEventListener("click", function() {
    document.getElementById("sidebar").classList.toggle("open");
});

// TEXTAREA AUTO HEIGHT

questionInput.addEventListener("input", function() {
    this.style.height = "auto";
    this.style.height = Math.min(this.scrollHeight, 130) + "px";
});

questionInput.addEventListener("keydown", function(event) {

    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        chatForm.requestSubmit();
    }

});
