// Use nginx reverse proxy path
const API = "/api/predict";

function loadSample() {
    fetch('/data/sample_input.json')
        .then(res => res.json())
        .then(data => {
            document.getElementById('input').value = JSON.stringify(data, null, 2);
        });
}

function predict() {
    const data = JSON.parse(document.getElementById('input').value);
    fetch(API, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data)
    })
        .then(res => res.json())
        .then(res => {
            document.getElementById('output').innerText = JSON.stringify(res, null, 2);
        });
}

// NEW: CSV Upload + Show Results
function uploadCSV() {
    const fileInput = document.getElementById('csvFile');
    const file = fileInput.files[0];

    const formData = new FormData();
    formData.append('file', file);

    fetch('/api/predict-batch', {
        method: 'POST',
        body: formData
    })
        .then(res => res.blob())
        .then(blob => blob.text())
        .then(text => {
            document.getElementById('output').innerText = text;
        });
}