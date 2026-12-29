const API_URL = "http://127.0.0.1:8000";


async function checkBackend() {
    const statusElement = document.getElementById("status");

    try {
        const response = await fetch(`${API_URL}/running`);
        const data = await response.json();

        statusElement.textContent = "Connected! Status: " + data.status;

    } catch (error) {
        statusElement.textContent = "Backend connection failed!";
    }
}



async function uploadDocument(event) {
    event.preventDefault();

    const fileInput = document.getElementById("documentFile");
    const uploadStatus = document.getElementById("uploadStatus");
    const file = fileInput.files[0];

    if (!file) {
        uploadStatus.textContent = "Please select a file.";
        return;
    }

    uploadStatus.textContent = "Uploading document...";

    const formData = new FormData();
    formData.append("file", file);

    try {
        const response = await fetch(`${API_URL}/documents/upload`, {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Upload failed");
        }

        uploadStatus.textContent =
            "Document uploaded successfully! ID: " + data.document_id;

        document.getElementById("documentId").value = data.document_id;

    } catch (error) {
        uploadStatus.textContent = "Upload failed: " + error.message;
    }
}



async function askQuestion(event) {
    event.preventDefault();

    const documentId = document.getElementById("documentId").value;
    const question = document.getElementById("question").value.trim();

    const answerElement = document.getElementById("answer");
    const sourcesElement = document.getElementById("sources");

    if (!documentId || !question) {
        answerElement.textContent = "Enter a document ID and question.";
        return;
    }

    answerElement.textContent = "Analyzing your question...";
    sourcesElement.textContent = "";

    try {
        const response = await fetch(`${API_URL}/ask`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                document_id: Number(documentId),
                question: question
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Question request failed");
        }

        answerElement.textContent = data.answer;

        data.sources.forEach(source => {
            const item = document.createElement("p");
            item.textContent =
                `File: ${source.filename} | Chunk: ${source.chunk_index}`;
            sourcesElement.appendChild(item);
        });

    } catch (error) {
        answerElement.textContent = error.message;
    }
}



document.getElementById("uploadButton")
    .addEventListener("click", uploadDocument);

document.getElementById("askButton")
    .addEventListener("click", askQuestion);



checkBackend();
