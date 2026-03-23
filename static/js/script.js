document.addEventListener('DOMContentLoaded', () => {
    const dropZone = document.getElementById('dropZone');
    const fileInput = document.getElementById('fileInput');
    const filePreview = document.getElementById('filePreview');
    const previewImg = document.getElementById('previewImg');
    const fileName = document.getElementById('fileName');
    const actionBar = document.getElementById('actionBar');
    const clearBtn = document.getElementById('clearBtn');
    const uploadForm = document.getElementById('uploadForm');
    const progressContainer = document.getElementById('progressContainer');
    const progressBar = document.getElementById('progressBar');
    const progressText = document.getElementById('progressText');
    const steps = document.querySelectorAll('.step');

    if (!dropZone) return; // Not on the home page

    // Drag & Drop Events
    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
        dropZone.addEventListener(eventName, preventDefaults, false);
    });

    function preventDefaults(e) {
        e.preventDefault();
        e.stopPropagation();
    }

    ['dragenter', 'dragover'].forEach(eventName => {
        dropZone.addEventListener(eventName, () => dropZone.classList.add('dragover'), false);
    });

    ['dragleave', 'drop'].forEach(eventName => {
        dropZone.addEventListener(eventName, () => dropZone.classList.remove('dragover'), false);
    });

    dropZone.addEventListener('drop', (e) => {
        const dt = e.dataTransfer;
        const files = dt.files;
        handleFiles(files);
    });

    fileInput.addEventListener('change', function() {
        handleFiles(this.files);
    });

    function handleFiles(files) {
        if (files.length === 0) return;
        
        const file = files[0];
        const isImage = file.type.startsWith('image/');
        const isVideo = file.type.startsWith('video/');
        
        // Validate
        if (!isImage && !isVideo) {
            alert('Please upload an image or video file.');
            return;
        }
        
        if (file.size > 64 * 1024 * 1024) {
            alert('File size exceeds the 64MB limit.');
            return;
        }

        // Setup File input (if dropped)
        if (fileInput.files.length === 0 || fileInput.files[0] !== file) {
            const dataTransfer = new DataTransfer();
            dataTransfer.items.add(file);
            fileInput.files = dataTransfer.files;
        }

        // Preview
        const reader = new FileReader();
        reader.onloadend = function() {
            const previewImg = document.getElementById('previewImg');
            const previewVideo = document.getElementById('previewVideo');
            
            if (isImage) {
                previewImg.src = reader.result;
                previewImg.classList.remove('hidden');
                previewVideo.classList.add('hidden');
            } else {
                previewVideo.src = reader.result;
                previewVideo.classList.remove('hidden');
                previewImg.classList.add('hidden');
            }
            
            fileName.textContent = file.name;
            
            // UI Toggle
            Array.from(dropZone.children).forEach(child => {
                if (child.id !== 'filePreview' && child.tagName !== 'INPUT') {
                    child.classList.add('hidden');
                }
            });
            filePreview.classList.remove('hidden');
            actionBar.classList.remove('hidden');
        }
        reader.readAsDataURL(file);
    }

    clearBtn.addEventListener('click', () => {
        fileInput.value = '';
        previewImg.src = '';
        fileName.textContent = '';
        
        // UI Toggle
        Array.from(dropZone.children).forEach(child => {
            if (child.id !== 'filePreview' && child.tagName !== 'INPUT') {
                child.classList.remove('hidden');
            }
        });
        filePreview.classList.add('hidden');
        actionBar.classList.add('hidden');
    });

    uploadForm.addEventListener('submit', (e) => {
        e.preventDefault(); // Prevent standard submission to show UI
        
        if (!fileInput.files.length) return;
        
        // UI changes for upload
        dropZone.classList.add('hidden');
        actionBar.classList.add('hidden');
        progressContainer.classList.remove('hidden');
        
        simulatePipeline();
    });

    function simulatePipeline() {
        // This is a mockup of the progress steps for better UI experience
        // In reality, this would be updated via WebSockets or polling, 
        // but since it's a synchronous HTTP request, we simulate it
        
        const file = fileInput.files[0];
        const isVideo = file && file.type.startsWith('video/');

        const timings = [500, 1500, 2500, 3500, 4500]; // ms
        const barWidths = [10, 30, 55, 80, 100]; // %
        const texts = isVideo ? [
            "Uploading video...",
            "Extracting frame...",
            "Analyzing manipulation...",
            "Detecting artifacts...",
            "Finalizing report..."
        ] : [
            "Uploading file...",
            "Running Compression Analysis...",
            "Computing Spectral Frequencies...",
            "Extracting Pattern Features...",
            "Running CNN Inference..."
        ];
        
        let currentStep = 0;
        
        const interval = setInterval(() => {
            if (currentStep >= steps.length) {
                clearInterval(interval);
                // Actually submit the form programmatically now
                uploadForm.submit();
                return;
            }
            
            // Update Bar
            progressBar.style.width = barWidths[currentStep] + '%';
            progressText.textContent = texts[currentStep];
            
            // Update Steps
            if (currentStep > 0) {
                steps[currentStep-1].classList.remove('active');
                steps[currentStep-1].classList.add('done');
                steps[currentStep-1].innerHTML = '<i class="fa-solid fa-check"></i> ' + steps[currentStep-1].textContent.trim();
            }
            
            steps[currentStep].classList.remove('pending');
            steps[currentStep].classList.add('active');
            
            if (currentStep === 0) {
                 steps[currentStep].innerHTML = '<i class="fa-solid fa-circle-notch fa-spin"></i> ' + steps[currentStep].textContent.trim();
            } else {
                 steps[currentStep].innerHTML = '<i class="fa-solid fa-gear fa-spin"></i> ' + steps[currentStep].textContent.trim();
            }
            
            currentStep++;
        }, 1000); // Step interval
    }
});
