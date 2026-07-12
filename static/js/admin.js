
document.addEventListener('DOMContentLoaded', async () => {
    const token = localStorage.getItem('token');
    try {
        const response = await fetch('/api/admin/stats', {
            headers: { 'Authorization': `Bearer ${token}` }
        });
        if (response.ok) {
            const stats = await response.json();
            document.getElementById('total-users').textContent = stats.total_users;
            document.getElementById('total-docs').textContent = stats.total_documents;
            document.getElementById('total-storage').textContent = `${(stats.total_storage_bytes / 1024 / 1024).toFixed(2)} MB`;
            document.getElementById('ai-requests').textContent = stats.ai_requests_count;
        }
    } catch (error) {
        console.error('Admin stats failed', error);
    }
});
