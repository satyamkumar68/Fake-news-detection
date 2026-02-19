document.getElementById('prediction-form').addEventListener('submit', function (e) {
    e.preventDefault();

    const text = document.getElementById('news_text').value;
    const resultDiv = document.getElementById('result');

    resultDiv.innerHTML = "Analyzing... <br> <small>Checking ML model and searching web...</small>";

    fetch('/predict', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ text: text }),
    })
        .then(response => response.json())
        .then(data => {
            if (data.prediction) {
                let html = `<h3>ML Prediction: <span style="color: ${data.prediction === 'REAL' ? 'green' : 'red'}">${data.prediction}</span></h3>`;

                if (data.search_results && data.search_results.length > 0) {
                    html += `<h4>Web Search Verification:</h4>`;
                    html += `<div class="search-results">`;
                    data.search_results.forEach(result => {
                        html += `
                        <div class="search-item">
                            <a href="${result.url}" target="_blank">${result.title}</a>
                            <p>${result.description}</p>
                        </div>
                    `;
                    });
                    html += `</div>`;
                } else {
                    html += `<p>No related news found on Google.</p>`;
                }

                resultDiv.innerHTML = html;
            } else if (data.error) {
                resultDiv.innerText = "Error: " + data.error;
                resultDiv.style.color = 'orange';
            }
        })
        .catch((error) => {
            console.error('Error:', error);
            resultDiv.innerText = "An error occurred during prediction.";
            resultDiv.style.color = 'red';
        });
});
