document.getElementById("predictBtn").addEventListener("click", async () => {
    // 1. Grab the HTML elements
    const screenTime = document.getElementById("screenTime").value;
    const phoneUsage = document.getElementById("phoneUsage").value;
    const sleepDuration = document.getElementById("sleepDuration").value;
    const resultText = document.getElementById("result");

    // NEW: Prevent empty inputs (Improvement 1)
    if (!screenTime || !phoneUsage || !sleepDuration) {
        resultText.style.color = "#d9534f";
        resultText.innerText = "Please fill in all fields.";
        return; // Stops the function from running the server request
    }

    // 2. Show a loading state to the user
    resultText.style.color = "#333";
    resultText.innerText = "Analyzing... 🧠";

    try {
        // 3. Talk to the Flask API
        const response = await fetch("http://127.0.0.1:5000/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                // NEW: Use Number() for cleaner, stricter conversion (Improvement 2)
                daily_screen_time_hours: Number(screenTime),
                phone_usage_before_sleep_minutes: Number(phoneUsage),
                sleep_duration_hours: Number(sleepDuration)
            })
        });

        // 4. Handle server errors gracefully
        if (!response.ok) {
            throw new Error(`Server responded with status: ${response.status}`);
        }
        
        // 5. Display the final AI prediction
        const data = await response.json();
        resultText.style.color = "#d9534f";
        resultText.innerText = "Stress Level: " + data.predicted_stress_level + " / 10";

    } catch (error) {
        // 6. Catch errors if the Flask server is turned off
        resultText.style.color = "#d9534f";
        resultText.innerText = "Error: Is the backend server running?";
        console.error("Fetch error:", error);
    }
});