document.addEventListener('DOMContentLoaded', () => {
    // Tab Orchestration
    const mTabs = document.querySelectorAll('.m-tab');
    const views = document.querySelectorAll('.view');
    
    let currentInputMode = 'upload'; 
    let selectedFile = null;

    mTabs.forEach(tab => {
        tab.addEventListener('click', () => {
            mTabs.forEach(t => t.classList.remove('active'));
            views.forEach(v => v.classList.remove('active-view'));
            
            tab.classList.add('active');
            const targetId = tab.getAttribute('data-target');
            document.getElementById(targetId).classList.add('active-view');
            
            currentInputMode = targetId === 'upload-view' ? 'upload' : 'text';
            updateTransmuteButton();
        });
    });

    // Portal Logic
    const dropZone = document.getElementById('drop-zone');
    const fileInput = document.getElementById('file-input');
    const fileInfo = document.getElementById('file-info');
    const fileNameDisplay = fileInfo.querySelector('.file-name');
    const removeFileBtn = document.getElementById('remove-file-btn');
    
    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
        dropZone.addEventListener(eventName, e => {
            e.preventDefault();
            e.stopPropagation();
        });
    });

    dropZone.addEventListener('click', () => fileInput.click());

    fileInput.addEventListener('change', function() {
        handlePortalDiscovery(this.files);
    });

    dropZone.addEventListener('drop', (e) => {
        handlePortalDiscovery(e.dataTransfer.files);
    });

    function handlePortalDiscovery(files) {
        if (files.length > 0) {
            const file = files[0];
            const name = file.name.toLowerCase();
            if (name.endsWith('.docx') || name.endsWith('.pdf')) {
                selectedFile = file;
                fileNameDisplay.textContent = file.name;
                dropZone.classList.add('hidden');
                fileInfo.classList.remove('hidden');
            } else {
                alert('The portal only accepts .docx or .pdf essences.');
            }
            updateTransmuteButton();
        }
    }

    removeFileBtn.addEventListener('click', () => {
        selectedFile = null;
        fileInput.value = '';
        fileInfo.classList.add('hidden');
        dropZone.classList.remove('hidden');
        updateTransmuteButton();
    });

    // Scribe logic
    const textInput = document.getElementById('text-input');
    textInput.addEventListener('input', updateTransmuteButton);

    function updateTransmuteButton() {
        const transmuteBtn = document.getElementById('format-btn');
        let isValid = false;
        if (currentInputMode === 'upload') {
            isValid = !!selectedFile;
        } else {
            isValid = textInput.value.trim() !== '';
        }
        transmuteBtn.style.opacity = isValid ? '1' : '0.3';
        transmuteBtn.style.pointerEvents = isValid ? 'all' : 'none';
    }

    // Manifestation (Formatting)
    const transmuteBtn = document.getElementById('format-btn');
    const modeSelect = document.getElementById('format-mode');
    const outputPlaceholder = document.getElementById('output-placeholder');
    const outputContent = document.getElementById('output-content');
    const copyBtn = document.getElementById('copy-btn');
    const downloadBtn = document.getElementById('download-btn');
    const btnText = transmuteBtn.querySelector('.btn-core');

    transmuteBtn.addEventListener('click', async () => {
        const mode = modeSelect.value;
        const originalText = btnText.textContent;
        
        btnText.textContent = 'Transmuting...';
        transmuteBtn.classList.add('pulsing'); // Pure visual 
        
        try {
            let response;
            if (currentInputMode === 'upload') {
                const formData = new FormData();
                formData.append('file', selectedFile);
                response = await fetch(`/format/file?mode=${mode}`, {
                    method: 'POST',
                    body: formData
                });
            } else {
                response = await fetch('/format/text', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ text: textInput.value, mode: mode })
                });
            }

            if (!response.ok) {
                const err = await response.json();
                throw new Error(err.detail || 'The transmutation failed.');
            }

            const data = await response.json();
            
            outputPlaceholder.classList.add('hidden');
            outputContent.classList.remove('hidden');
            
            // Render manifestation
            if (typeof marked !== 'undefined') {
                outputContent.innerHTML = marked.parse(data.formatted);
            } else {
                outputContent.innerText = data.formatted;
            }
            
            // ACTIVATE BUTTONS explicitly
            copyBtn.removeAttribute('disabled');
            downloadBtn.removeAttribute('disabled');
            copyBtn.disabled = false;
            downloadBtn.disabled = false;

        } catch (error) {
            alert(`Echo: ${error.message}`);
        } finally {
            btnText.textContent = 'Transmute';
            transmuteBtn.classList.remove('pulsing');
        }
    });

    copyBtn.addEventListener('click', async () => {
        try {
            const textToCopy = outputContent.innerText || outputContent.textContent;
            await navigator.clipboard.writeText(textToCopy);
            
            const originalIcon = copyBtn.innerHTML;
            copyBtn.innerHTML = '✓';
            setTimeout(() => { copyBtn.innerHTML = originalIcon; }, 2000);
        } catch (err) {
            console.error('Clipboard error:', err);
            alert('Failed to echo to clipboard.');
        }
    });

    downloadBtn.addEventListener('click', async () => {
        try {
            const response = await fetch('/export/docx');
            if (!response.ok) throw new Error('Extraction failed.');
            
            // Use a dynamic link to force download without changing current page
            const link = document.createElement('a');
            link.href = '/outputs/output.docx?t=' + new Date().getTime(); // Cache busting
            link.download = 'output.docx';
            document.body.appendChild(link);
            link.click();
            document.body.removeChild(link);
        } catch (err) {
            alert(err.message);
        }
    });
});
