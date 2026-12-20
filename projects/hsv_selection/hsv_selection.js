const imageInput = document.getElementById('fileInput');
const preview = document.getElementById('imageSrc');
const imageStatus = document.getElementById('hsv-image-status');
const thresholdStatus = document.getElementById('hsv-threshold-status');
const controls = document.getElementById('hsv-controls');
const rangeName = document.getElementById('add_inp');
const saveButton = document.getElementById('add_btn');
const download = document.getElementById('exportJSON');
const exportStatus = document.getElementById('hsv-export-status');
const channels = ['Hue', 'Saturation', 'Value'];
const fields = ['h_low', 's_low', 'v_low', 'h_high', 's_high', 'v_high'].map(key => ({
    key,
    slider: document.getElementById(key),
    number: document.getElementById('out_' + key),
}));
const savedRanges = new Map();
let sourceMat;
let hsvMat;
let displayedUrl;
let imageRequest = 0;
let frame = 0;

function updateThresholds() {
    const values = fields.map(field => field.number.valueAsNumber);
    const invalidNumber = fields.some(field => !Number.isInteger(field.number.valueAsNumber) || !field.number.validity.valid);
    const invalidChannel = channels.findIndex((_, index) => values[index] > values[index + 3]);
    let message = '';
    if (invalidNumber) {
        message = 'Enter a whole number within each field’s range.';
    } else if (invalidChannel !== -1) {
        message = channels[invalidChannel] + ': the lower bound must be at or below the upper bound.';
    }

    thresholdStatus.textContent = message;
    saveButton.disabled = controls.disabled || Boolean(message);
    cancelAnimationFrame(frame);
    if (hsvMat && !message) {
        frame = requestAnimationFrame(() => renderMask(values));
    } else if (hsvMat) {
        clearMask();
    }
}

function clearMask() {
    for (const id of ['maskOutput', 'bitwiseandOutput']) {
        const canvas = document.getElementById(id);
        canvas.getContext('2d').clearRect(0, 0, canvas.width, canvas.height);
    }
}

function renderMask(values) {
    let lower;
    let upper;
    let mask;
    let filtered;
    try {
        lower = new cv.Mat(hsvMat.rows, hsvMat.cols, hsvMat.type(), [...values.slice(0, 3), 0]);
        upper = new cv.Mat(hsvMat.rows, hsvMat.cols, hsvMat.type(), [...values.slice(3), 255]);
        mask = new cv.Mat();
        filtered = new cv.Mat();
        cv.inRange(hsvMat, lower, upper, mask);
        cv.bitwise_and(sourceMat, sourceMat, filtered, mask);
        cv.imshow('maskOutput', mask);
        cv.imshow('bitwiseandOutput', filtered);
    } catch (error) {
        clearMask();
        thresholdStatus.textContent = 'Could not update the image mask.';
    } finally {
        lower?.delete();
        upper?.delete();
        mask?.delete();
        filtered?.delete();
    }
}

for (const {slider, number} of fields) {
    slider.addEventListener('input', () => {
        number.value = slider.value;
        updateThresholds();
    });
    number.addEventListener('input', () => {
        if (number.value && number.validity.valid) {
            slider.value = number.value;
        }
        updateThresholds();
    });
}

document.getElementById('hsv-reset').addEventListener('click', () => {
    for (const {slider, number} of fields) {
        slider.value = slider.defaultValue;
        number.value = number.defaultValue;
    }
    updateThresholds();
});

imageInput.addEventListener('change', async () => {
    const file = imageInput.files[0];
    if (!file) return;

    const request = ++imageRequest;
    if (file.type ? !['image/png', 'image/jpeg'].includes(file.type) : !/\.(png|jpe?g)$/i.test(file.name)) {
        imageStatus.textContent = 'Choose a PNG or JPEG image.';
        imageInput.value = '';
        return;
    }

    imageStatus.textContent = 'Opening image…';
    const url = URL.createObjectURL(file);
    const image = new Image();
    image.src = url;
    let nextSource;
    let nextHsv;
    try {
        await image.decode();
        if (request !== imageRequest) return;

        const scale = Math.min(1, 320 / image.naturalWidth, 240 / image.naturalHeight);
        const source = document.createElement('canvas');
        source.width = Math.max(1, Math.round(image.naturalWidth * scale));
        source.height = Math.max(1, Math.round(image.naturalHeight * scale));
        source.getContext('2d').drawImage(image, 0, 0, source.width, source.height);
        nextSource = cv.imread(source);
        nextHsv = new cv.Mat();
        cv.cvtColor(nextSource, nextHsv, cv.COLOR_RGB2HSV);
        cv.imshow('hsvOutput', nextHsv);

        sourceMat?.delete();
        hsvMat?.delete();
        sourceMat = nextSource;
        hsvMat = nextHsv;
        nextSource = nextHsv = null;
        if (displayedUrl) URL.revokeObjectURL(displayedUrl);
        preview.src = url;
        displayedUrl = url;
        imageStatus.textContent = 'Preview: ' + source.width + ' × ' + source.height + ' pixels.';
        updateThresholds();
    } catch (error) {
        if (request === imageRequest) {
            imageStatus.textContent = 'Could not open this image. Choose a valid PNG or JPEG.';
            imageInput.value = '';
        }
    } finally {
        if (url !== displayedUrl) URL.revokeObjectURL(url);
        nextSource?.delete();
        nextHsv?.delete();
    }
});

document.getElementById('hsv-export').addEventListener('submit', event => {
    event.preventDefault();
    if (saveButton.disabled) return;
    const name = rangeName.value.trim();
    if (!name) {
        exportStatus.textContent = 'Enter a name for this range.';
        rangeName.focus();
        return;
    }
    const alreadySaved = savedRanges.has(name);
    savedRanges.set(name, Object.fromEntries(fields.map(({key, number}) => [key, number.valueAsNumber])));
    const json = JSON.stringify(Object.fromEntries(savedRanges), null, 2);
    download.href = 'data:application/json;charset=utf-8,' + encodeURIComponent(json);
    download.hidden = false;
    exportStatus.textContent = (alreadySaved ? 'Updated ' : 'Saved ') + name + '. ' + savedRanges.size + ' in export.';
    rangeName.value = '';
});

function onOpenCvReady() {
    document.getElementById('loading_text').hidden = true;
    imageInput.disabled = false;
    controls.disabled = false;
    updateThresholds();
}
