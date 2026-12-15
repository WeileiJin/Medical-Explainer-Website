
const fileInput = document.getElementById("fileInput");

const medicalText = document.getElementById("medicalText");

const simplifyBtn = document.getElementById("simplifyBtn");

const result = document.getElementById("result");


// Show selected file name

fileInput.addEventListener("change", function() {

    if (fileInput.files.length > 0) {

        result.innerText =
            "Selected file: " + fileInput.files[0].name;

    }

});


// Handle simplify button


simplifyBtn.addEventListener("click", async function() {

    const text = medicalText.value.trim();

    if (text === "") {
        result.innerText =
            "Please enter your medical instructions first.";
        return;
    }

    result.innerText = "Sending instructions...";

    try {

        // Send text to the C++ backend
        const response = await fetch("/api/simplify", {

            method: "POST",

            headers: {
                "Content-Type": "text/plain"
            },

            body: text

        });

        // Receive response from C++
        const message = await response.text();

        // Display response
        result.innerText = message;

    }

    catch (error) {

        result.innerText = "Connection failed!";

        console.error(error);

    }

});
;
