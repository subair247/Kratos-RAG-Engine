document.addEventListener("DOMContentLoaded", () => {
    const chatScroller = document.getElementById("chat-scroller");
    const queryForm = document.getElementById("query-form");
    const userInput = document.getElementById("user-input");
    const submitBtn = document.getElementById("submit-btn");
    const clearBtn = document.getElementById("clear-session-btn");
    const spinner = document.getElementById("loading-spinner");
    const sessionDisplay = document.getElementById("session-display");
    const tokenDisplay = document.getElementById("token-display");

    let sessionId = localStorage.getItem("rag_session_token");
    if (!sessionId) {
        sessionId = "sec_sess_" + Math.random().toString(36).substring(2, 15);
        localStorage.setItem("rag_session_token", sessionId);
    }
    sessionDisplay.textContent = sessionId;

    function renderMessage(role, text) {
        const node = document.createElement("div");
        node.classList.add("message-node", role);

        const label = document.createElement("div");
        label.classList.add("bubble-label");
        label.textContent = role === "user" ? "You" : "RAG Assistant";

        const content = document.createElement("div");
        content.classList.add("bubble-content");
        content.textContent = text;

        node.appendChild(label);
        node.appendChild(content);
        chatScroller.appendChild(node);
        
        chatScroller.scrollTop = chatScroller.scrollHeight;
    }

    clearBtn.addEventListener("click", () => {
        const newId = "sec_sess_" + Math.random().toString(36).substring(2, 15);
        localStorage.setItem("rag_session_token", newId);
        sessionId = newId;
        sessionDisplay.textContent = sessionId;
        tokenDisplay.textContent = "0";
        
        const nodes = chatScroller.querySelectorAll(".message-node");
        nodes.forEach(n => n.remove());
    });

    queryForm.addEventListener("submit", async (e) => {
        e.preventDefault();
        const messageText = userInput.value.trim();
        if (!messageText) return;

        renderMessage("user", messageText);
        userInput.value = "";
        
        userInput.disabled = true;
        submitBtn.disabled = true;
        spinner.classList.remove("hidden");

        try {
            const apiResponse = await fetch("/api/chat", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    sessionId: sessionId,
                    message: messageText
                })
            });

            if (!apiResponse.ok) {
                throw new Error(`HTTP network anomaly detected: Status ${apiResponse.status}`);
            }

            const payload = await apiResponse.json();
            renderMessage("assistant", payload.reply);
            tokenDisplay.textContent = payload.tokensUsed;

        } catch (error) {
            renderMessage("assistant", `Pipeline fault error: ${error.message}`);
        } finally {
            userInput.disabled = false;
            submitBtn.disabled = false;
            spinner.classList.add("hidden");
            userInput.focus();
        }
    });
});