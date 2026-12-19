def hsv_range(channel, bound, maximum, initial):
    range_id = f"{channel.lower()}_{bound}"
    names = {"H": "Hue", "S": "Saturation", "V": "Value"}
    return f"""<div class="range-control">
              <label for="{range_id}">{channel}</label>
              <input type="range" id="{range_id}" min="0" max="{maximum}" value="{initial}" disabled
                     aria-label="{names[channel]} {bound}">
              <input type="number" id="out_{range_id}" min="0" max="{maximum}" value="{initial}"
                     aria-label="{names[channel]} {bound} value">
            </div>"""


HSV = f"""
    <div class="tool-workspace">
      <p class="tool-status" id="loading_text" role="status">Loading OpenCV…</p>
      <div class="tool-file">
        <label for="fileInput">Choose a PNG or JPEG</label>
        <input type="file" id="fileInput" name="file" accept="image/png,image/jpeg">
      </div>
      <div class="tool-split">
        <section class="tool-panel">
          <h2>Image previews</h2>
          <div class="image-previews">
            <figure><figcaption>Original</figcaption><div><img id="imageSrc" alt="Uploaded image"></div></figure>
            <figure><figcaption>HSV</figcaption><div><canvas id="hsvOutput" aria-label="HSV image"></canvas></div></figure>
            <figure><figcaption>Mask</figcaption><div><canvas id="maskOutput" aria-label="Threshold mask"></canvas></div></figure>
            <figure><figcaption>Masked image</figcaption><div><canvas id="bitwiseandOutput" aria-label="Masked image"></canvas></div></figure>
          </div>
        </section>
        <div class="tool-controls">
          <section class="tool-panel">
            <h2>HSV thresholds</h2>
            <fieldset>
              <legend>Lower bound</legend>
              {hsv_range('H', 'low', 180, 0)}
              {hsv_range('S', 'low', 255, 0)}
              {hsv_range('V', 'low', 255, 0)}
            </fieldset>
            <fieldset>
              <legend>Upper bound</legend>
              {hsv_range('H', 'high', 180, 180)}
              {hsv_range('S', 'high', 255, 255)}
              {hsv_range('V', 'high', 255, 255)}
            </fieldset>
          </section>
          <section class="tool-panel">
            <h2>Export ranges</h2>
            <div class="tool-field">
              <label for="add_inp">Range name</label>
              <input id="add_inp" type="text">
            </div>
            <div class="tool-actions">
              <button id="add_btn" type="button">Add range</button>
              <a id="exportJSON" href="#exportJSON" onclick="handleDownloadClick(this);">Download JSON</a>
            </div>
          </section>
        </div>
      </div>
    </div>
    <script src="hsv_selection.js"></script>
    <script async src="../opencv.js" onload="onOpenCvReady();"></script>"""


ARUCO = """
    <div class="tool-workspace">
      <p class="tool-status" id="loading_text" role="status">Loading OpenCV…</p>
      <div class="tool-split marker-tool">
        <section class="tool-panel">
          <h2>Marker settings</h2>
          <div class="tool-field">
            <label for="dictionary">Dictionary</label>
            <select name="dict" id="dictionary">
              <option value="orig" data-width="5" data-height="5">ArUco Original</option>
              <option selected value="4x4" data-width="4" data-height="4">4 × 4</option>
              <option value="5x5" data-width="5" data-height="5">5 × 5</option>
              <option value="6x6" data-width="6" data-height="6">6 × 6</option>
              <option value="7x7" data-width="7" data-height="7">7 × 7</option>
            </select>
          </div>
          <div class="tool-field">
            <label for="id_aruco">Marker ID</label>
            <input id="id_aruco" type="number" min="0" max="999">
          </div>
          <div class="tool-field">
            <label for="size_aruco">Print size (mm)</label>
            <input id="size_aruco" type="number" min="1" max="1000000">
          </div>
          <div class="tool-actions">
            <a id="downloadSVG" href="#downloadSVG" onclick="handleDownloadClick(this);">Download SVG</a>
          </div>
        </section>
        <section class="tool-panel">
          <h2>Preview</h2>
          <div class="marker-preview"><canvas id="aruco" aria-label="Generated ArUco marker"></canvas></div>
        </section>
      </div>
    </div>
    <script src="aruco_generation.js"></script>
    <script async src="../opencv.js" onload="onOpenCvReady();"></script>"""


QR = """
    <div class="tool-workspace qr-tool">
      <section class="tool-panel">
        <h2>Clipboard image</h2>
        <div id="paste_area" class="paste-area">
          <p>Copy an image with a QR code, then paste it on this page.</p>
          <p><kbd>Ctrl</kbd> + <kbd>V</kbd> or <kbd>⌘</kbd> + <kbd>V</kbd></p>
          <img id="preview" alt="Pasted image">
        </div>
      </section>
      <section class="tool-panel">
        <h2>Scan result</h2>
        <output id="qr-result" aria-live="polite">Waiting for an image.</output>
      </section>
    </div>
    <script type="module" src="qr_code.js"></script>"""


TOOLS = (
    ("HSV Selection", "Adjust hue, saturation, and value thresholds and preview the mask on an uploaded image.",
     "projects/hsv_selection/hsv_selection.html", HSV),
    ("ArUco Generation", "Choose a dictionary and marker ID, preview the marker, and download it as an SVG.",
     "projects/aruco_generation/aruco_generation.html", ARUCO),
    ("QR Code Scanner", "Read the QR code in an image from your clipboard.",
     "projects/qr_code/qr_code.html", QR),
)
