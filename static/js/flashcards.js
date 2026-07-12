
document.getElementById('generate-btn')?.addEventListener('click', async () => {
    const container = document.getElementById('flashcards-container');
    container.innerHTML = 'Generating...';
    
    const token = localStorage.getItem('token');
    // For demo, we'll use a placeholder text or get it from a selected doc
    const text = "Artificial Intelligence is the simulation of human intelligence by machines...";
    
    try {
        const response = await fetch('/api/ai/flashcards', {
            method: 'POST',
            headers: { 
                'Authorization': `Bearer ${token}`,
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ text })
        });
        
        const cards = await response.json();
        container.innerHTML = cards.map(c => `
            <div class="flashcard" onclick="this.classList.toggle('flipped')">
                <div class="front">${c.question}</div>
                <div class="back">${c.answer}</div>
            </div>
        `).join('');
    } catch (error) {
        container.innerHTML = 'Failed to generate flashcards.';
    }
});
