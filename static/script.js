const slider = document.getElementById("quality");
const output = document.getElementById("qualityValue");
const imageInput = document.getElementById("imageInput");
const previewSize = document.getElementById("previewSize");

slider.oninput = function() {
  output.innerText = this.value;
  updatePreview();
}

imageInput.onchange = updatePreview;

function updatePreview() {
  const file = imageInput.files[0];
  if (!file) return;

  const quality = slider.value / 100;
  const approxSize = Math.round(file.size * quality / 1024); // KB
  previewSize.innerText = `Approx. compressed size: ${approxSize} KB`;
}
