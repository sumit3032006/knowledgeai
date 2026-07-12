
document.addEventListener('DOMContentLoaded', async () => {
    const token = localStorage.getItem('token');
    if (!token) {
        window.location.href = '/login';
        return;
    }

    try {
        const response = await fetch('/api/documents/', {
            headers: { 'Authorization': `Bearer ${token}` }
        });
        
        if (response.ok) {
            const docs = await response.json();
            document.getElementById('doc-count').textContent = docs.length;
            
            const totalSize = docs.reduce((acc, doc) => acc + doc.size, 0);
            document.getElementById('storage-used').textContent = `${(totalSize / 1024 / 1024).toFixed(2)} MB`;
            
            const activityList = document.getElementById('recent-activity');
            activityList.innerHTML = docs.slice(0, 5).map(doc => `<li>Uploaded ${doc.filename}</li>`).join('') || '<li>No recent activity</li>';
        }
    } catch (error) {
        console.error('Failed to load dashboard data', error);
    }
});
