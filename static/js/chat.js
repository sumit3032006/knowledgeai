
let currentSessionId = null;

async function createNewChat() {
    const token = localStorage.getItem('token');
    const response = await fetch('/api/chat/sessions', {
        method: 'POST',
        headers: { 'Authorization': `Bearer ${token}` }
    });
    const session = await response.json();
    currentSessionId = session.id;
    document.getElementById('chat-messages').innerHTML = '';
    loadChatHistory();
}

async function loadChatHistory() {
    const token = localStorage.getItem('token');
    const response = await fetch('/api/chat/sessions', {
        headers: { 'Authorization': `Bearer ${token}` }
    });
    const sessions = await response.json();
    const list = document.getElementById('chat-history-list');
    list.innerHTML = sessions.map(s => `
        <div class="history-item ${s.id === currentSessionId ? 'active' : ''}" onclick="selectSession(${s.id})">
            ${s.title}
        </div>
    `).join('');
}

async function selectSession(id) {
    currentSessionId = id;
    loadChatHistory();
    // Load messages for this session
}

async function handleChatSubmit(e) {
    e.preventDefault();
    const input = document.getElementById('chat-input');
    const message = input.value.trim();
    if (!message || !currentSessionId) return;

    appendMessage('user', message);
    input.value = '';

    const token = localStorage.getItem('token');
    try {
        const response = await fetch(`/api/chat/sessions/${currentSessionId}/messages?message=${encodeURIComponent(message)}`, {
            method: 'POST',
            headers: { 'Authorization': `Bearer ${token}` }
        });
        const result = await response.json();
        appendMessage('assistant', result.answer, result.sources);
    } catch (error) {
        appendMessage('assistant', 'Sorry, I encountered an error.');
    }
}

function appendMessage(role, content, sources = []) {
    const area = document.getElementById('chat-messages');
    const div = document.createElement('div');
    div.className = `message ${role}`;
    
    let html = MarkdownRenderer.render(content);
    if (sources && sources.length > 0) {
        html += '<div class="sources">';
        sources.forEach(s => {
            html += `<span class="source-tag">Source: ${s.filename} (Page ${s.page})</span>`;
        });
        html += '</div>';
    }
    
    div.innerHTML = html;
    area.appendChild(div);
    area.scrollTop = area.scrollHeight;
}

document.getElementById('chat-form').addEventListener('submit', handleChatSubmit);
document.getElementById('new-chat-btn').addEventListener('click', createNewChat);
document.getElementById('voice-btn').addEventListener('click', () => {
    speechService.startListening(text => {
        document.getElementById('chat-input').value = text;
    });
});

document.addEventListener('DOMContentLoaded', () => {
    loadChatHistory();
});
