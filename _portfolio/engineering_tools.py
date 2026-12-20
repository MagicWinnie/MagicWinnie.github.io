def hsv_range(channel, bound, maximum, initial):
    range_id = f"{channel.lower()}_{bound}"
    names = {"H": "Hue", "S": "Saturation", "V": "Value"}
    return f"""<div class="range-control">
              <label for="{range_id}">{channel}</label>
              <input type="range" id="{range_id}" min="0" max="{maximum}" value="{initial}"
                     aria-label="{names[channel]} {bound}">
              <input type="number" id="out_{range_id}" min="0" max="{maximum}" value="{initial}"
                     aria-label="{names[channel]} {bound} value">
            </div>"""


HSV = f"""
    <div class="tool-workspace">
      <p class="tool-status" id="loading_text" role="status">Loading OpenCV…</p>
      <div class="tool-file">
        <label for="fileInput">Choose a PNG or JPEG</label>
        <input type="file" id="fileInput" name="file" accept="image/png,image/jpeg" disabled>
      </div>
      <p class="tool-status" id="hsv-image-status" role="status"></p>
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
            <fieldset id="hsv-controls" disabled>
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
              <button id="hsv-reset" type="button">Reset thresholds</button>
            </fieldset>
            <p class="tool-status" id="hsv-threshold-status" role="status"></p>
          </section>
          <section class="tool-panel">
            <h2>Export ranges</h2>
            <form id="hsv-export">
              <div class="tool-field">
                <label for="add_inp">Range name</label>
                <input id="add_inp" type="text" required>
              </div>
              <div class="tool-actions">
                <button id="add_btn" type="submit" disabled>Save range</button>
                <a id="exportJSON" download="data.json" hidden>Download JSON</a>
              </div>
            </form>
            <p class="tool-status" id="hsv-export-status" role="status">No ranges saved.</p>
          </section>
        </div>
      </div>
    </div>
    <script src="hsv_selection.js"></script>
    <script src="../opencv-loader.js"></script>"""


ARUCO = """
    <div class="tool-workspace">
      <p class="tool-status" id="loading_text" role="status">Loading OpenCV…</p>
      <div class="tool-split marker-tool">
        <section class="tool-panel">
          <h2>Marker settings</h2>
          <fieldset id="aruco-settings" disabled>
            <div class="tool-field">
              <label for="dictionary">Marker family</label>
              <select id="dictionary">
                <option value="orig" data-cells="5">ArUco Original</option>
                <option selected value="4x4" data-cells="4">4 × 4</option>
                <option value="5x5" data-cells="5">5 × 5</option>
                <option value="6x6" data-cells="6">6 × 6</option>
                <option value="7x7" data-cells="7">7 × 7</option>
              </select>
            </div>
            <div class="tool-field" id="dictionary-size-field">
              <label for="dictionary-size">Markers in dictionary</label>
              <select id="dictionary-size">
                <option value="auto" selected>Automatic</option>
                <option value="50">50</option>
                <option value="100">100</option>
                <option value="250">250</option>
                <option value="1000">1,000</option>
              </select>
            </div>
            <div class="tool-field">
              <label for="id_aruco">Marker ID</label>
              <input id="id_aruco" type="number" min="0" max="999" value="0" required aria-describedby="aruco-status">
            </div>
            <div class="tool-field">
              <label for="size_aruco">Marker width (mm)</label>
              <input id="size_aruco" type="number" min="1" max="1000000" value="200" required aria-describedby="aruco-status">
            </div>
          </fieldset>
          <p class="tool-status" id="aruco-status" role="status"></p>
          <div class="tool-actions">
            <a id="downloadSVG" download="aruco.svg" hidden>Download SVG</a>
          </div>
        </section>
        <section class="tool-panel">
          <h2>Preview</h2>
          <div class="marker-preview"><canvas id="aruco" aria-label="Generated ArUco marker" hidden></canvas></div>
        </section>
      </div>
    </div>
    <script src="aruco_generation.js"></script>
    <script src="../opencv-loader.js"></script>"""


QR = """
    <div class="tool-workspace qr-tool">
      <section class="tool-panel">
        <h2>Scan an image</h2>
        <div id="paste_area" class="paste-area">
          <div class="tool-field">
            <label for="qr-file">Choose an image</label>
            <input id="qr-file" type="file" accept="image/*">
          </div>
          <p>You can also drop an image here or paste it with <kbd>Ctrl</kbd> + <kbd>V</kbd> or <kbd>⌘</kbd> + <kbd>V</kbd>.</p>
          <img id="preview" alt="Image being scanned" hidden>
        </div>
      </section>
      <section class="tool-panel">
        <h2>Scan result</h2>
        <p class="tool-status" id="qr-status" role="status">Waiting for an image.</p>
        <output id="qr-result" aria-live="polite" hidden></output>
        <button id="qr-copy" type="button" hidden>Copy result</button>
      </section>
    </div>
    <script type="module" src="qr_code.js"></script>"""


TOOLS = (
    ("HSV Selection", "Adjust hue, saturation, and value thresholds and preview the mask on an uploaded image.",
     "projects/hsv_selection/hsv_selection.html", HSV),
    ("ArUco Generation", "Choose a dictionary and marker ID, preview the marker, and download it as an SVG.",
     "projects/aruco_generation/aruco_generation.html", ARUCO),
    ("QR Code Scanner", "Read a QR code from an image you choose, drop, or paste.",
     "projects/qr_code/qr_code.html", QR),
)
