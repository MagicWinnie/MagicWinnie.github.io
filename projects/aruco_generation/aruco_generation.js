const settings = document.getElementById('aruco-settings');
const family = document.getElementById('dictionary');
const dictionarySize = document.getElementById('dictionary-size');
const dictionarySizeField = document.getElementById('dictionary-size-field');
const markerId = document.getElementById('id_aruco');
const markerWidth = document.getElementById('size_aruco');
const preview = document.getElementById('aruco');
const download = document.getElementById('downloadSVG');
const statusMessage = document.getElementById('aruco-status');
const sizes = [50, 100, 250, 1000];

function updateMarker() {
    const isOriginal = family.value === 'orig';
    const automatic = dictionarySize.value === 'auto';
    const id = markerId.valueAsNumber;
    const width = markerWidth.valueAsNumber;
    const maxId = isOriginal ? 1023 : (automatic ? sizes.at(-1) : Number(dictionarySize.value)) - 1;
    dictionarySize.disabled = isOriginal;
    dictionarySizeField.hidden = isOriginal;
    markerId.max = maxId;
    const validId = markerId.validity.valid && Number.isInteger(id);
    const validWidth = markerWidth.validity.valid && Number.isInteger(width);
    markerId.setAttribute('aria-invalid', String(!validId));
    markerWidth.setAttribute('aria-invalid', String(!validWidth));
    download.hidden = true;
    download.removeAttribute('href');
    preview.hidden = true;

    if (!validId) {
        statusMessage.textContent = 'Enter a marker ID from 0 to ' + maxId + '.';
        return;
    }
    if (!validWidth) {
        statusMessage.textContent = 'Enter a whole marker width from 1 to 1,000,000 mm.';
        return;
    }

    const capacity = automatic ? sizes.find(size => id < size) : Number(dictionarySize.value);
    const dictionary = isOriginal ? 'DICT_ARUCO_ORIGINAL' : 'DICT_' + family.value.toUpperCase() + '_' + capacity;
    const cells = Number(family.selectedOptions[0].dataset.cells) + 2;
    let marker;
    let cvDictionary;

    try {
        marker = new cv.Mat();
        cvDictionary = cv.getPredefinedDictionary(cv[dictionary]);
        cv.generateImageMarker(cvDictionary, id, cells, marker, 1);
        const whiteCells = [];
        for (let y = 0; y < cells; y++) {
            for (let x = 0; x < cells; x++) {
                if (marker.ucharPtr(y, x)[0] > 127) whiteCells.push([x, y]);
            }
        }

        drawPreview(cells, whiteCells);
        const whiteSquares = whiteCells.map(([x, y]) => `<rect x="${x}" y="${y}" width="1" height="1" fill="white"/>`).join('');
        const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${cells} ${cells}" width="${width}mm" height="${width}mm" shape-rendering="crispEdges"><rect width="${cells}" height="${cells}" fill="black"/>${whiteSquares}</svg>`;
        download.href = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg);
        preview.hidden = false;
        download.hidden = false;
        const lastId = isOriginal ? maxId : capacity - 1;
        statusMessage.textContent = 'Using ' + dictionary + ' (IDs 0–' + lastId + ').';
    } catch (error) {
        statusMessage.textContent = 'Could not generate this marker. Check the dictionary and marker ID.';
    } finally {
        marker?.delete();
        cvDictionary?.delete();
    }
}

function drawPreview(cells, whiteCells) {
    const cellSize = Math.floor(200 / cells);
    const markerSize = cells * cellSize;
    const margin = 15;
    preview.width = preview.height = markerSize + 2 * margin;
    const context = preview.getContext('2d');
    context.fillStyle = 'white';
    context.fillRect(0, 0, preview.width, preview.height);
    context.fillStyle = 'black';
    context.fillRect(margin, margin, markerSize, markerSize);
    context.fillStyle = 'white';
    for (const [x, y] of whiteCells) {
        context.fillRect(margin + x * cellSize, margin + y * cellSize, cellSize, cellSize);
    }
}

settings.addEventListener('input', updateMarker);

function onOpenCvReady() {
    if (typeof cv.getPredefinedDictionary !== 'function' || typeof cv.generateImageMarker !== 'function') {
        document.getElementById('loading_text').textContent = 'ArUco is unavailable in this OpenCV build.';
        return;
    }
    document.getElementById('loading_text').hidden = true;
    settings.disabled = false;
    updateMarker();
}
