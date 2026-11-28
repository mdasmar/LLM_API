
const chatForm = document.getElementById("chatForm");
const chatBox = document.getElementById("chatBox");
const messageInput = document.getElementById("message");
const apiKeyInput = document.getElementById("apiKey");
const temperatureInput = document.getElementById("temperature");
const modeInput = document.getElementById("mode");
const sendBtn = document.getElementById("sendBtn");
const clearBtn = document.getElementById("clearBtn");
const statusText = document.getElementById("status");


// Check API health
async function checkHealth() {
    try {
        const response = await fetch("/health");

        if (!response.ok) {
            throw new Error("Server unavailable");
        }

        const data = await response.json();

        statusText.textContent = "● Server " + data.status;
        statusText.style.color = "#22c55e";

    } catch (error) {
        statusText.textContent = "● Server Offline";
        statusText.style.color = "#ef4444";
    }
}

checkHealth();


// Add message to chat box
function addMessage(text, type) {
    const div = document.createElement("div");

    div.className = "message " + type;
    div.textContent = text;

    chatBox.appendChild(div);
    chatBox.scrollTop = chatBox.scrollHeight;

    return div;
}


// Send message
chatForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    const message = messageInput.value.trim();
    const apiKey = apiKeyInput.value.trim();
    const temperature = Number(temperatureInput.value);
    const mode = modeInput.value;

    if (message.length < 2) {
        alert("Enter at least 2 characters.");
        return;
    }

    if (!apiKey) {
        alert("Please enter your API key.");
        return;
    }

    addMessage(message, "user");

    messageInput.value = "";
    sendBtn.disabled = true;
    clearBtn.disabled = true;
    sendBtn.textContent = "Sending...";

    const botMessage = addMessage("Thinking...", "bot");

    try {
        const endpoint = mode === "stream"
            ? "/v1/stream"
            : "/v1/chat";

        const response = await fetch(endpoint, {
            method: "POST",

            headers: {
                "Content-Type": "application/json",
                "X-API-KEY": apiKey
            },

            body: JSON.stringify({
                message: message,
                temperature: temperature
            })
        });

        if (!response.ok) {
            const error = await response.json();

            throw new Error(
                typeof error.detail === "string"
                    ? error.detail
                    : JSON.stringify(error.detail)
            );
        }

        // Streaming response
        if (mode === "stream") {
            botMessage.textContent = "";

            const reader = response.body.getReader();
            const decoder = new TextDecoder();

            while (true) {
                const { done, value } = await reader.read();

                if (done) break;

                botMessage.textContent += decoder.decode(
                    value,
                    { stream: true }
                );

                chatBox.scrollTop = chatBox.scrollHeight;
            }

            botMessage.textContent += decoder.decode();

        } else {

            // Normal response
            const data = await response.json();

            botMessage.textContent = data.answer;

            botMessage.textContent +=
                "\n\nModel: " + data.model;

            botMessage.textContent +=
                "\nCached: " + (data.cached ? "Yes" : "No");
        }

    } catch (error) {
        botMessage.className = "message error";
        botMessage.textContent = "Error: " + error.message;

    } finally {
        sendBtn.disabled = false;
        clearBtn.disabled = false;
        sendBtn.textContent = "Send";

        chatBox.scrollTop = chatBox.scrollHeight;
        messageInput.focus();
    }
});


// Clear chat
clearBtn.addEventListener("click", function () {
    chatBox.innerHTML = "";

    addMessage("Hello! How can I help you today?", "bot");
});


// Send message using Enter
messageInput.addEventListener("keydown", function (event) {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();

        if (!sendBtn.disabled) {
            chatForm.requestSubmit();
        }
    }
});
