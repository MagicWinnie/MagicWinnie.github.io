import QrScanner from '../qr-scanner.min.js?v=1.4.2';

const fileInput = document.getElementById('qr-file');
const dropArea = document.getElementById('paste_area');
const preview = document.getElementById('preview');
const statusMessage = document.getElementById('qr-status');
const result = document.getElementById('qr-result');
const copy = document.getElementById('qr-copy');
let scanRequest = 0;
let displayedUrl;

async function scanImage(file) {
    const request = ++scanRequest;
    preview.hidden = true;
    preview.removeAttribute('src');
    if (displayedUrl) URL.revokeObjectURL(displayedUrl);
    displayedUrl = undefined;
    result.textContent = '';
    result.hidden = true;
    copy.hidden = true;
    if (file.type && !file.type.startsWith('image/')) {
        statusMessage.textContent = 'Choose an image file.';
        return;
    }

    statusMessage.textContent = 'Opening image…';
    const url = URL.createObjectURL(file);
    const image = new Image();
    image.src = url;
    try {
        await image.decode();
        if (request !== scanRequest) return;

        displayedUrl = url;
        preview.src = url;
        preview.hidden = false;
        statusMessage.textContent = 'Scanning image…';
        const {data} = await QrScanner.scanImage(image, {returnDetailedScanResult: true});
        if (request !== scanRequest) return;

        result.textContent = data;
        result.hidden = copy.hidden = !data;
        statusMessage.textContent = data ? 'QR code found.' : 'The QR code contains no text.';
    } catch (error) {
        if (request !== scanRequest) return;
        if (!displayedUrl) {
            statusMessage.textContent = 'Could not open this image. Try another image file.';
        } else {
            statusMessage.textContent = error === QrScanner.NO_QR_CODE_FOUND
                ? 'No QR code found. Try a sharper image or crop closer to the code.'
                : 'Could not scan this image. Try a different file.';
        }
    } finally {
        if (url !== displayedUrl) URL.revokeObjectURL(url);
    }
}

fileInput.addEventListener('change', () => {
    const file = fileInput.files[0];
    if (file) scanImage(file);
    fileInput.value = '';
});

document.addEventListener('paste', event => {
    const item = Array.from(event.clipboardData?.items ?? []).find(item => item.type.startsWith('image/'));
    const file = item?.getAsFile();
    if (!file) return;
    event.preventDefault();
    scanImage(file);
});

dropArea.addEventListener('dragover', event => {
    if (!event.dataTransfer.types.includes('Files')) return;
    event.preventDefault();
    event.dataTransfer.dropEffect = 'copy';
    dropArea.classList.add('is-dragging');
});
dropArea.addEventListener('dragleave', event => {
    if (!dropArea.contains(event.relatedTarget)) dropArea.classList.remove('is-dragging');
});
dropArea.addEventListener('drop', event => {
    const file = event.dataTransfer.files[0];
    dropArea.classList.remove('is-dragging');
    if (!file) return;
    event.preventDefault();
    scanImage(file);
});

copy.addEventListener('click', async () => {
    const request = scanRequest;
    try {
        await navigator.clipboard.writeText(result.textContent);
        if (request === scanRequest) statusMessage.textContent = 'Copied result.';
    } catch (error) {
        if (request === scanRequest) statusMessage.textContent = 'Could not access the clipboard. Select the result to copy it.';
    }
});
