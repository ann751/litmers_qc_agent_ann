// Script to upload file using JavaScript
// Find file input (might be hidden)
const findFileInput = () => {
    // Try multiple selectors
    let fileInput = document.querySelector('input[type="file"]');
    if (!fileInput) {
        // Check if there's a hidden input
        const inputs = document.querySelectorAll('input');
        for (let input of inputs) {
            if (input.type === 'file') {
                fileInput = input;
                break;
            }
        }
    }
    return fileInput;
};

// Create file from base64
const base64Data = 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==';
const byteCharacters = atob(base64Data);
const byteNumbers = new Array(byteCharacters.length);
for (let i = 0; i < byteCharacters.length; i++) {
    byteNumbers[i] = byteCharacters.charCodeAt(i);
}
const byteArray = new Uint8Array(byteNumbers);
const blob = new Blob([byteArray], {type: 'image/png'});
const file = new File([blob], 'test_banner_image.png', {type: 'image/png'});

// Try to set file
const fileInput = findFileInput();
if (fileInput) {
    // Use DataTransfer API
    const dataTransfer = new DataTransfer();
    dataTransfer.items.add(file);
    fileInput.files = dataTransfer.files;
    
    // Trigger events
    fileInput.dispatchEvent(new Event('change', {bubbles: true}));
    fileInput.dispatchEvent(new Event('input', {bubbles: true}));
    
    return `File set successfully. Files count: ${fileInput.files.length}`;
} else {
    return 'File input not found';
}
