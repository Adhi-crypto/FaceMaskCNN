document.addEventListener("DOMContentLoaded", () => {
  // Animate the confidence bar width (set via data attribute to avoid inline styles)
  const confidenceBar = document.getElementById("confidence-bar");
  if (confidenceBar) {
    const confidence = confidenceBar.getAttribute("data-confidence") || "0";
    requestAnimationFrame(() => {
      confidenceBar.style.width = `${confidence}%`;
    });
  }

  const dropZone = document.getElementById("drop-zone");
  const fileInput = document.getElementById("file-input");
  const previewImage = document.getElementById("preview-image");
  const dropZoneContent = document.getElementById("drop-zone-content");
  const clearBtn = document.getElementById("clear-btn");
  const form = document.getElementById("upload-form");
  const predictBtn = document.getElementById("predict-btn");
  const btnSpinner = document.getElementById("btn-spinner");
  const btnLabel = document.getElementById("btn-label");

  function showPreview(file) {
    if (!file) return;
    const reader = new FileReader();
    reader.onload = (e) => {
      previewImage.src = e.target.result;
      previewImage.classList.remove("hidden");
      dropZoneContent.classList.add("hidden");
      clearBtn.classList.remove("hidden");
    };
    reader.readAsDataURL(file);
  }

  // File chosen via click
  fileInput.addEventListener("change", () => {
    if (fileInput.files && fileInput.files[0]) {
      showPreview(fileInput.files[0]);
    }
  });

  // Drag and drop handlers
  ["dragenter", "dragover"].forEach((evt) => {
    dropZone.addEventListener(evt, (e) => {
      e.preventDefault();
      e.stopPropagation();
      dropZone.classList.add("border-brand-500", "bg-brand-50/40");
    });
  });

  ["dragleave", "drop"].forEach((evt) => {
    dropZone.addEventListener(evt, (e) => {
      e.preventDefault();
      e.stopPropagation();
      dropZone.classList.remove("border-brand-500", "bg-brand-50/40");
    });
  });

  dropZone.addEventListener("drop", (e) => {
    const file = e.dataTransfer.files[0];
    if (file) {
      fileInput.files = e.dataTransfer.files;
      showPreview(file);
    }
  });

  // Remove image
  clearBtn.addEventListener("click", (e) => {
    e.preventDefault();
    fileInput.value = "";
    previewImage.src = "";
    previewImage.classList.add("hidden");
    dropZoneContent.classList.remove("hidden");
    clearBtn.classList.add("hidden");
  });

  // Loading state on submit
  form.addEventListener("submit", () => {
    if (!fileInput.files || !fileInput.files[0]) return;
    predictBtn.disabled = true;
    btnSpinner.classList.remove("hidden");
    btnLabel.textContent = "Analyzing...";
  });
});