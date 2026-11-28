const chat = document.getElementById("chat");
const input = document.getElementById("message");
const form = document.getElementById("chatForm");
const button = form.querySelector("button");
const tempInput = document.getElementById("temperature");
const tempValue = document.getElementById("tempValue");

tempInput.addEventListener("input", () => {
    tempValue.textContent = tempInput.value;
});

let streaming = false;

function setMode(mode) {
    streaming = mode;
    document.getElementById("stream").classList.toggle("active", mode);
    document.getElementById("normal").classList.toggle("active", !mode);
}

function addMessage(text, role) {
    const div = document.createElement("div");
    div.className = role;
    div.textContent = text;
    chat.appendChild(div);
    chat.scrollTop = chat.scrollHeight;
    return div;
}

form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const message = input.value.trim();
    const apiKey = document.getElementById("apiKey").value.trim();
    const mode = streaming;
    const temperature = parseFloat(tempInput.value);   // add this line

    if (!apiKey) return alert("Enter your API key");
    if (message.length < 2 || button.disabled) return;

    addMessage(message, "user");
    input.value = "";
    button.disabled = true;

    const reply = addMessage("Thinking...", "assistant");

    try {
        const response = await fetch(
            mode ? "/v1/stream" : "/v1/chat", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                    "X-API-KEY": apiKey
                },
                body: JSON.stringify({
                    message: message,
                    temperature: temperature
                })
            }
        );

        if (!response.ok) {
            const error = await response.json().catch(() => ({}));
            throw new Error(error.detail || `Error: ${response.status}`);
        }

        if (mode) {
            const reader = response.body.getReader();
            const decoder = new TextDecoder();

            reply.textContent = "";

            while (true) {
                const { done, value } = await reader.read();

                if (done) break;

                reply.textContent += decoder.decode(value, {
                    stream: true
                });

                chat.scrollTop = chat.scrollHeight;
            }

            reply.textContent += decoder.decode();

        } else {
            const data = await response.json();
            reply.textContent = data.answer;
        }

    } catch (error) {
        reply.textContent = error.message;
    } finally {
        button.disabled = false;
        chat.scrollTop = chat.scrollHeight;
    }
});
