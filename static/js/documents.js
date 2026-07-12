
async function loadDocuments() {
    const token = localStorage.getItem('token');
    const tbody = document.getElementById('document-table-body');
    
    try {
        const response = await fetch('/api/documents/', {
            headers: { 'Authorization': `Bearer ${token}` }
        });

        if (response.ok) {
            const docs = await response.json();
            tbody.innerHTML = docs.map(doc => `
                <tr>
                    <td>${doc.filename}</td>
                    <td>${(doc.size / 1024).toFixed(1)} KB</td>
                    <td>${doc.status}</td>
                    <td>${new Date(doc.uploaded_at).toLocaleDateString()}</td>
                    <td>
                        <button onclick="deleteDoc(${doc.id})">Delete</button>
                    </td>
                </tr>
            `).join('');
        }
    } catch (error) {
        console.error('Failed to load documents', error);
    }
}

async function deleteDoc(id) {
    if (!confirm('Are you sure?')) return;
    const token = localStorage.getItem('token');
    
    try {
        const response = await fetch(`/api/documents/${id}`, {
            method: 'DELETE',
            headers: { 'Authorization': `Bearer ${token}` }
        });
        
        if (response.ok) {
            loadDocuments();
        }
    } catch (error) {
        console.error('Delete failed', error);
    }
}

document.addEventListener('DOMContentLoaded', loadDocuments);
