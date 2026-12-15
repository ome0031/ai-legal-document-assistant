
const API_URL = "http://127.0.0.1:8000";

async function checkBackend() {

    const statusElement = document.getElementById("status");

    statusElement.innerText = "Checking backend...";

    try {
        const response = await fetch(`${API_URL}/running`);

        if (!response.ok) {
            throw new Error("Backend request failed");
        }

        const data = await response.json();

        statusElement.innerText =
            "Connected! Status: " + data.status;

    } catch (error) {

        statusElement.innerText =
            "Backend connection failed!";

        console.error(error);
    }
}

// Check connection when the page loads
checkBackend();
