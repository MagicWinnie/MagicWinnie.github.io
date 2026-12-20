// Build and license from the OpenCV 4.14.0 release.
(() => {
    const script = document.createElement('script');
    const status = document.getElementById('loading_text');
    script.src = new URL('opencv.js?v=4.14.0', document.currentScript.src);

    function reportError() {
        if (status) {
            status.hidden = false;
            status.textContent = 'Could not load OpenCV. Refresh the page to retry.';
        }
    }

    function initialize(runtime) {
        if (typeof runtime?.Mat !== 'function' || typeof window.onOpenCvReady !== 'function') {
            reportError();
            return;
        }
        window.cv = runtime;
        window.onOpenCvReady();
    }

    script.onerror = reportError;
    script.onload = () => {
        const runtime = window.cv;
        if (typeof runtime?.then === 'function') {
            runtime.then(initialize, reportError);
        } else {
            initialize(runtime);
        }
    };
    document.head.append(script);
})();
