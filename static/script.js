/**
 * Customer Support Chatbot - Frontend Script
 */

document.addEventListener("DOMContentLoaded", () => {
    const chatForm = document.getElementById("chatForm");
    const userInput = document.getElementById("userInput");
    const chatMessages = document.getElementById("chatMessages");
    const sendButton = document.getElementById("sendButton");

    // Set welcome message time
    const welcomeTime = document.getElementById("welcomeTime");
    if (welcomeTime) {
        welcomeTime.textContent = getCurrentTime();
    }

    function getCurrentTime() {
        const now = new Date();
        return now.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
    }

    function addMessage(content, isUser) {
        const messageDiv = document.createElement("div");
        messageDiv.className = `message ${isUser ? "user-message" : "bot-message"}`;

        const avatarClass = isUser ? "user-avatar" : "bot-avatar";
        const avatarLetter = isUser ? "U" : "B";

        messageDiv.innerHTML = `
            <div class="message-avatar ${avatarClass}">${avatarLetter}</div>
            <div class="message-bubble">
                <p>${escapeHtml(content)}</p>
                <span class="message-time">${getCurrentTime()}</span>
            </div>
        `;

        chatMessages.appendChild(messageDiv);
        scrollToBottom();
    }

    function escapeHtml(text) {
        const div = document.createElement("div");
        div.textContent = text;
        return div.innerHTML;
    }

    function addTypingIndicator() {
        const typingDiv = document.createElement("div");
        typingDiv.className = "message bot-message";
        typingDiv.id = "typingIndicator";
        typingDiv.innerHTML = `
            <div class="message-avatar bot-avatar">B</div>
            <div class="message-bubble">
                <div class="typing-indicator">
                    <span></span><span></span><span></span>
                </div>
            </div>
        `;
        chatMessages.appendChild(typingDiv);
        scrollToBottom();
    }

    function removeTypingIndicator() {
        const typing = document.getElementById("typingIndicator");
        if (typing) typing.remove();
    }

    function scrollToBottom() {
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    async function sendMessage() {
        const message = userInput.value.trim();
        if (!message) return;

        addMessage(message, true);
        userInput.value = "";
        sendButton.disabled = true;
        addTypingIndicator();

        try {
            const response = await fetch("/chat", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify({ message }),
            });

            const data = await response.json();
            removeTypingIndicator();

            if (response.ok) {
                addMessage(data.response || "Sorry, I couldn't process that.", false);
            } else {
                addMessage("Sorry, something went wrong. Please try again.", false);
            }
        } catch (err) {
            removeTypingIndicator();
            addMessage("Unable to connect. Please check your connection and try again.", false);
        } finally {
            sendButton.disabled = false;
            userInput.focus();
        }
    }

    chatForm.addEventListener("submit", (e) => {
        e.preventDefault();
        sendMessage();
    });

    userInput.addEventListener("keydown", (e) => {
        if (e.key === "Enter" && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    });

    userInput.focus();
});
