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

    // Drag and drop with smooth animations
    uploadArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        uploadArea.classList.add('drag-over');
    });

    uploadArea.addEventListener('dragleave', (e) => {
        if (e.target === uploadArea) {
            uploadArea.classList.remove('drag-over');
        }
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

    // Process button click with animation
    processBtn.addEventListener('click', () => {
        processBtn.style.transform = 'scale(0.95)';
        setTimeout(() => {
            processBtn.style.transform = 'scale(1)';
            processFiles();
        }, 100);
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
            li.style.opacity = '0';
            li.style.transform = 'translateX(-20px)';
            li.innerHTML = `
                <span>📄 ${file.name}</span>
                <small>${formatFileSize(file.size)}</small>
            `;
            filesDisplay.appendChild(li);
            
            // Animate list items
            setTimeout(() => {
                li.style.transition = 'all 0.3s ease';
                li.style.opacity = '1';
                li.style.transform = 'translateX(0)';
            }, index * 100);
        });

        uploadArea.style.opacity = '1';
        uploadArea.style.transition = 'opacity 0.3s ease';
        uploadArea.style.opacity = '0';
        
        setTimeout(() => {
            uploadArea.style.display = 'none';
            fileList.style.display = 'block';
            fileList.style.opacity = '0';
            fileList.style.transform = 'translateY(20px)';
            
            requestAnimationFrame(() => {
                fileList.style.transition = 'all 0.4s ease';
                fileList.style.opacity = '1';
                fileList.style.transform = 'translateY(0)';
            });
        }, 300);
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

        // Smooth transition to progress
        fileList.style.transition = 'all 0.3s ease';
        fileList.style.opacity = '0';
        fileList.style.transform = 'scale(0.95)';
        
        setTimeout(() => {
            fileList.style.display = 'none';
            progress.style.display = 'block';
            progress.style.opacity = '0';
            
            requestAnimationFrame(() => {
                progress.style.transition = 'all 0.4s ease';
                progress.style.opacity = '1';
            });
        }, 300);

        fetch(apiEndpoint, {
            method: 'POST',
            body: formData
        })
        .then(response => response.json())
        .then(data => {
            progress.style.transition = 'all 0.3s ease';
            progress.style.opacity = '0';
            
            setTimeout(() => {
                progress.style.display = 'none';
                
                if (data.success) {
                    showResult(data);
                } else {
                    showError(data.error || '处理失败');
                }
            }, 300);
        })
        .catch(err => {
            progress.style.transition = 'all 0.3s ease';
            progress.style.opacity = '0';
            
            setTimeout(() => {
                progress.style.display = 'none';
                showError('网络错误: ' + err.message);
            }, 300);
        });
    }

    function showResult(data) {
        result.style.display = 'block';
        result.style.opacity = '0';
        result.style.transform = 'scale(0.8)';
        
        requestAnimationFrame(() => {
            result.style.transition = 'all 0.5s cubic-bezier(0.175, 0.885, 0.32, 1.275)';
            result.style.opacity = '1';
            result.style.transform = 'scale(1)';
        });
        
        const downloadBtn = document.getElementById('downloadBtn');
        downloadBtn.href = data.download_url;

        // Show compression info if available
        if (data.original_size && data.compressed_size) {
            const compressionInfo = document.getElementById('compressionInfo');
            if (compressionInfo) {
                compressionInfo.innerHTML = `
                    <p><strong>原始大小:</strong> ${formatFileSize(data.original_size)}</p>
                    <p><strong>压缩后大小:</strong> ${formatFileSize(data.compressed_size)}</p>
                    <p><strong>减小:</strong> ${data.reduction}%</p>
                `;
            }
        }
    }

    function showError(message) {
        error.style.display = 'block';
        error.style.opacity = '0';
        error.style.transform = 'scale(0.8)';
        
        requestAnimationFrame(() => {
            error.style.transition = 'all 0.5s cubic-bezier(0.175, 0.885, 0.32, 1.275)';
            error.style.opacity = '1';
            error.style.transform = 'scale(1)';
        });
        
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
        uploadArea.addEventListener('click', (e) => {
            if (e.target !== fileInput) {
                fileInput.click();
            }
        });
    }

    // Add smooth scroll behavior for navigation
    const navLinks = document.querySelectorAll('.nav-menu a');
    navLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            // Add click animation
            link.style.transform = 'scale(0.95)';
            setTimeout(() => {
                link.style.transform = 'scale(1)';
            }, 100);
        });
    });

    // Animate tool cards on scroll
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach((entry, index) => {
            if (entry.isIntersecting) {
                setTimeout(() => {
                    entry.target.style.opacity = '1';
                    entry.target.style.transform = 'translateY(0)';
                }, index * 100);
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);

    const toolCards = document.querySelectorAll('.tool-card');
    toolCards.forEach(card => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(30px)';
        card.style.transition = 'all 0.6s cubic-bezier(0.175, 0.885, 0.32, 1.275)';
        observer.observe(card);
    });

    const featureCards = document.querySelectorAll('.feature');
    featureCards.forEach(card => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(30px)';
        card.style.transition = 'all 0.6s cubic-bezier(0.175, 0.885, 0.32, 1.275)';
        observer.observe(card);
    });

    // Add parallax effect to hero section
    const hero = document.querySelector('.hero');
    if (hero) {
        window.addEventListener('scroll', () => {
            const scrolled = window.pageYOffset;
            const rate = scrolled * 0.5;
            hero.style.transform = `translateY(${rate}px)`;
        });
    }

    // Add button hover sound effect (visual feedback)
    const buttons = document.querySelectorAll('.btn');
    buttons.forEach(btn => {
        btn.addEventListener('mouseenter', () => {
            btn.style.transition = 'all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275)';
        });
    });
});
