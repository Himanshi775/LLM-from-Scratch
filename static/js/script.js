const currentModelLabel = document.getElementById('current-model');

document.getElementById('send-button').addEventListener('click', sendMessage);
document.getElementById('message-input').addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        sendMessage();
    }
});

currentModelLabel.textContent = 'Currently using: My GPT-2';

function sendMessage() {
    const input = document.getElementById('message-input');
    const message = input.value.trim();
    if (message === '') return;
    addMessage('user', message);
    input.value = '';
    // Show loading
    addMessage('bot', 'Thinking...');
    fetch('/generate', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ prompt: message, model: 'llama3' }),
    })
    .then(response => response.json())
    .then(data => {
        const chatBox = document.getElementById('chat-box');
        const lastMessage = chatBox.lastElementChild;
        if (lastMessage && lastMessage.textContent === 'Thinking...') {
            chatBox.removeChild(lastMessage);
        }
        addMessage('bot', data.response);
    })
    .catch(error => {
        console.error('Error:', error);
        const chatBox = document.getElementById('chat-box');
        const lastMessage = chatBox.lastElementChild;
        if (lastMessage && lastMessage.textContent === 'Thinking...') {
            chatBox.removeChild(lastMessage);
        }
        addMessage('bot', 'Sorry, an error occurred.');
    });
}

function addMessage(sender, text) {
    const chatBox = document.getElementById('chat-box');
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message ' + sender;
    messageDiv.textContent = text;
    chatBox.appendChild(messageDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}