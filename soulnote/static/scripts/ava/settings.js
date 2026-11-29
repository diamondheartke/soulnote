
document.addEventListener("DOMContentLoaded", () => {
    const themeSlider = document.getElementById("themeSlider");
    const themeDescription = document.getElementById("themeDescription");
    const themeDots = document.querySelectorAll(".theme-dot");

    const personalityInput = document.getElementById("avaPersonality");
    const characterCount = document.getElementById("personalityCharCount");
    const resetPersonality = document.getElementById("resetPersonality");

    const themes = [
        {
            name: "twilight",
            description: "Quiet, atmospheric and reflective."
        },
        {
            name: "daylight",
            description: "Bright, gentle and peaceful."
        },
        {
            name: "cyber",
            description: "Futuristic, vivid and electric."
        }
    ];

    function applyTheme(index) {
        const theme = themes[index];

        if (!theme) return;

        document.documentElement.dataset.theme = theme.name;

        if (themeDescription) {
            themeDescription.textContent = theme.description;
        }

        themeDots.forEach((dot, dotIndex) => {
            dot.classList.toggle(
                "active",
                dotIndex === index
            );
        });

        if (themeSlider) {
            themeSlider.value = index;
        }
    }

    if (themeSlider) {
        themeSlider.addEventListener("input", () => {
            applyTheme(Number(themeSlider.value));
        });
    }

    // Initialize theme from the slider's numeric value.
    if (themeSlider) {
        applyTheme(Number(themeSlider.value));
    }

    function updateCharacterCount() {
        if (!personalityInput || !characterCount) return;

        characterCount.textContent =
            `${personalityInput.value.length} / 12000`;
    }

    if (personalityInput) {
        personalityInput.addEventListener(
            "input",
            updateCharacterCount
        );

        updateCharacterCount();
    }

    if (resetPersonality && personalityInput) {
        resetPersonality.addEventListener("click", () => {
            // The browser resets the textarea to its original value.
            setTimeout(updateCharacterCount, 0);
        });
    }
});
