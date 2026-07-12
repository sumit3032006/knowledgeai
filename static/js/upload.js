
const dropZone = document.getElementById('drop-zone');
const fileInput = document.getElementById('file-input');
const progressContainer = document.getElementById('upload-progress-container');

dropZone?.addEventListener('click', () => fileInput.click());

dropZone?.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropZone.classList.add('dragover');
});

dropZone?.addEventListener('dragleave', () => dropZone.classList.remove('dragover'));

dropZone?.addEventListener('drop', (e) => {
    e.preventDefault();
    dropZone.classList.remove('dragover');
    handleFiles(e.dataTransfer.files);
});

fileInput?.addEventListener('change', (e) => handleFiles(e.target.files));

async function handleFiles(files) {
    const token = localStorage.getItem('token');
    
    for (const file of files) {
        const formData = new FormData();
        formData.append('file', file);

        const progressDiv = document.createElement('div');
        progressDiv.textContent = `Uploading ${file.name}...`;
        progressContainer.appendChild(progressDiv);

        try {
            const response = await fetch('/api/documents/upload', {
                method: 'POST',
                headers: { 'Authorization': `Bearer ${token}` },
                body: formData
            });

            if (response.ok) {
                progressDiv.textContent = `Uploaded ${file.name} successfully!`;
                setTimeout(() => progressDiv.remove(), 3000);
                // Refresh document list if on documents page
                if (typeof loadDocuments === 'function') loadDocuments();
            } else {
                progressDiv.textContent = `Failed to upload ${file.name}`;
            }
        } catch (error) {
            progressDiv.textContent = `Error uploading ${file.name}`;
        }
    }
}
