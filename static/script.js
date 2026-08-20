document.addEventListener("DOMContentLoaded", function () {

    const fileInput =
        document.getElementById("bird_image");

    const dropZone =
        document.getElementById("dropZone");

    const uploadContent =
        document.getElementById("uploadContent");

    const previewContainer =
        document.getElementById("previewContainer");

    const imagePreview =
        document.getElementById("imagePreview");

    const fileName =
        document.getElementById("fileName");

    const removeImage =
        document.getElementById("removeImage");

    const predictionForm =
        document.getElementById("predictionForm");

    const predictBtn =
        document.getElementById("predictBtn");

    const buttonText =
        document.getElementById("buttonText");

    const loadingText =
        document.getElementById("loadingText");

    const themeToggle =
        document.getElementById("themeToggle");


    // ==========================================
    // IMAGE SELECTION
    // ==========================================

    if (fileInput) {

        fileInput.addEventListener(
            "change",
            function () {

                if (this.files.length > 0) {

                    showPreview(
                        this.files[0]
                    );

                }

            }
        );

    }


    // ==========================================
    // SHOW PREVIEW
    // ==========================================

    function showPreview(file) {

        if (!file.type.startsWith("image/")) {

            alert(
                "Please select a valid image file."
            );

            return;
        }

        fileName.textContent =
            file.name;

        const reader =
            new FileReader();

        reader.onload = function (event) {

            imagePreview.src =
                event.target.result;

            uploadContent.classList.add(
                "hidden"
            );

            previewContainer.classList.remove(
                "hidden"
            );

        };

        reader.readAsDataURL(file);

    }


    // ==========================================
    // DRAG & DROP
    // ==========================================

    if (dropZone) {

        dropZone.addEventListener(
            "dragover",
            function (event) {

                event.preventDefault();

                dropZone.classList.add(
                    "dragover"
                );

            }
        );


        dropZone.addEventListener(
            "dragleave",
            function () {

                dropZone.classList.remove(
                    "dragover"
                );

            }
        );


        dropZone.addEventListener(
            "drop",
            function (event) {

                event.preventDefault();

                dropZone.classList.remove(
                    "dragover"
                );

                const files =
                    event.dataTransfer.files;

                if (files.length > 0) {

                    fileInput.files =
                        files;

                    showPreview(
                        files[0]
                    );

                }

            }
        );

    }


    // ==========================================
    // REMOVE IMAGE
    // ==========================================

    if (removeImage) {

        removeImage.addEventListener(
            "click",
            function () {

                fileInput.value = "";

                imagePreview.src = "";

                previewContainer.classList.add(
                    "hidden"
                );

                uploadContent.classList.remove(
                    "hidden"
                );

            }
        );

    }


    // ==========================================
    // LOADING STATE
    // ==========================================

    if (predictionForm) {

        predictionForm.addEventListener(
            "submit",
            function () {

                if (!fileInput.files.length) {

                    alert(
                        "Please select a bird image first."
                    );

                    return;

                }

                predictBtn.disabled = true;

                buttonText.classList.add(
                    "hidden"
                );

                loadingText.classList.remove(
                    "hidden"
                );

            }
        );

    }


    // ==========================================
    // DARK MODE
    // ==========================================

    if (themeToggle) {

        const savedTheme =
            localStorage.getItem(
                "birdai-theme"
            );

        if (savedTheme === "dark") {

            document.body.classList.add(
                "dark"
            );

            themeToggle.textContent =
                "☀️";

        }


        themeToggle.addEventListener(
            "click",
            function () {

                document.body.classList.toggle(
                    "dark"
                );

                const isDark =
                    document.body.classList.contains(
                        "dark"
                    );

                if (isDark) {

                    themeToggle.textContent =
                        "☀️";

                    localStorage.setItem(
                        "birdai-theme",
                        "dark"
                    );

                } else {

                    themeToggle.textContent =
                        "🌙";

                    localStorage.setItem(
                        "birdai-theme",
                        "light"
                    );

                }

            }
        );

    }

});


// ==========================================
// RESET
// ==========================================

function resetPrediction() {

    window.location.href = "/";

}