let selectedFiles = [];

function initFileUpload(apiEndpoint, allowedExtensions, multipleFiles = false, extraParams = {}) {
    const uploadArea = document.getElementById('uploadArea');
    const fileInput = document.getElementById('fileInput');
    const fileList = document.getElementById('fileList');
    const filesDisplay = document.getElementById('files');
    const processBtn = document.getElementById('processBtn');
    const progress = document.getElementById('progress');
    const result = document.getElementById('result');
    const error = document.getElementById('error');

    if (multipleFiles) {
        fileInput.setAttribute('multiple', 'multiple');
    }

    // Drag and drop
    uploadArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        uploadArea.classList.add('drag-over');
    });

    uploadArea.addEventListener('dragleave', () => {
        uploadArea.classList.remove('drag-over');
    });

    uploadArea.addEventListener('drop', (e) => {
        e.preventDefault();
        uploadArea.classList.remove('drag-over');
        const files = Array.from(e.dataTransfer.files);
        handleFiles(files);
    });

    // File input change
    fileInput.addEventListener('change', (e) => {
        const files = Array.from(e.target.files);
        handleFiles(files);
    });

    // Process button click
    processBtn.addEventListener('click', () => {
        processFiles();
    });

    function handleFiles(files) {
        if (!multipleFiles && files.length > 1) {
            files = [files[0]];
        }

        const validFiles = files.filter(file => {
            const ext = file.name.split('.').pop().toLowerCase();
            return allowedExtensions.includes(ext);
        });

        if (validFiles.length === 0) {
            showError('请选择有效的文件格式');
            return;
        }

        selectedFiles = validFiles;
        displayFiles();
    }

    function displayFiles() {
        filesDisplay.innerHTML = '';
        selectedFiles.forEach((file, index) => {
            const li = document.createElement('li');
            li.innerHTML = `
                <span>${file.name}</span>
                <small>${formatFileSize(file.size)}</small>
            `;
            filesDisplay.appendChild(li);
        });

        uploadArea.style.display = 'none';
        fileList.style.display = 'block';
    }

    function processFiles() {
        const formData = new FormData();

        if (multipleFiles) {
            selectedFiles.forEach(file => {
                formData.append('files[]', file);
            });
        } else {
            formData.append('file', selectedFiles[0]);
        }

        // Add extra parameters
        for (const [key, valueFunc] of Object.entries(extraParams)) {
            const value = valueFunc();
            if (value) {
                formData.append(key, value);
            }
        }

        fileList.style.display = 'none';
        progress.style.display = 'block';

        fetch(apiEndpoint, {
            method: 'POST',
            body: formData
        })
        .then(response => response.json())
        .then(data => {
            progress.style.display = 'none';

            if (data.success) {
                showResult(data);
            } else {
                showError(data.error || '处理失败');
            }
        })
        .catch(err => {
            progress.style.display = 'none';
            showError('网络错误: ' + err.message);
        });
    }

    function showResult(data) {
        result.style.display = 'block';
        const downloadBtn = document.getElementById('downloadBtn');
        downloadBtn.href = data.download_url;

        // Show compression info if available
        if (data.original_size && data.compressed_size) {
            const compressionInfo = document.getElementById('compressionInfo');
            if (compressionInfo) {
                compressionInfo.innerHTML = `
                    <p>原始大小: ${formatFileSize(data.original_size)}</p>
                    <p>压缩后大小: ${formatFileSize(data.compressed_size)}</p>
                    <p>减小: ${data.reduction}%</p>
                `;
            }
        }
    }

    function showError(message) {
        error.style.display = 'block';
        document.getElementById('errorMessage').textContent = message;
    }

    function formatFileSize(bytes) {
        if (bytes === 0) return '0 Bytes';
        const k = 1024;
        const sizes = ['Bytes', 'KB', 'MB', 'GB'];
        const i = Math.floor(Math.log(bytes) / Math.log(k));
        return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
    }
}

// Make the upload area clickable
document.addEventListener('DOMContentLoaded', () => {
    const uploadArea = document.getElementById('uploadArea');
    const fileInput = document.getElementById('fileInput');

    if (uploadArea && fileInput) {
        uploadArea.addEventListener('click', () => {
            fileInput.click();
        });
    }
});
