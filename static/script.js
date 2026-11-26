
const revealButton = document.getElementById("reveal-button");
const wordGrid = document.getElementById("word-grid");
const wordInfo = document.getElementById("word-info");
const revealedWord = document.getElementById("revealed-word");
const wordMeaning = document.getElementById("word-meaning");
const message = document.getElementById("message");
const todayDate = document.getElementById("today-date");

// Display today's date
todayDate.textContent = new Date().toLocaleDateString("en-IN", {
    day: "numeric",
    month: "long",
    year: "numeric"
});

// Reveal today's word
revealButton.addEventListener("click", async () => {
    revealButton.disabled = true;
    revealButton.textContent = "Revealing...";
    message.textContent = "";

    try {
        const response = await fetch("/word/today");

        if (!response.ok) {
            throw new Error("Could not retrieve today's word.");
        }

        const data = await response.json();
        const word = data.word.toUpperCase();

        // Clear previous tiles
        wordGrid.innerHTML = "";

        // Create one tile for each letter
        for (const letter of word) {
            const tile = document.createElement("div");
            tile.classList.add("tile");
            tile.textContent = letter;
            wordGrid.appendChild(tile);
        }

        // Reveal letters one by one
        const tiles = document.querySelectorAll(".tile");

        tiles.forEach((tile, index) => {
            setTimeout(() => {
                tile.classList.add("revealed");
            }, index * 300);
        });

        // Display word information
        revealedWord.textContent = word;
        wordMeaning.textContent = "Your word of the day is " + word + ".";
        wordInfo.hidden = false;

        revealButton.textContent = "Word Revealed";
        
    } catch (error) {
        message.textContent = error.message;
        revealButton.disabled = false;
        revealButton.textContent = "Try Again";
    }
});
