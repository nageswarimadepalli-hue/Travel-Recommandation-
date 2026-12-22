/* ==========================================================================
   Travel Advisor JavaScript - Dynamic Interactions & AJAX Helpers
   ========================================================================== */

document.addEventListener("DOMContentLoaded", function () {
    // 1. Image Load Error Fallback Handler
    const images = document.querySelectorAll("img");
    images.forEach(img => {
        img.addEventListener("error", function () {
            this.onerror = null;
            this.src = "https://images.unsplash.com/photo-1488646953014-85cb44e25828?q=80&w=800";
            this.alt = "Travel Destination";
        });
    });

    // 2. Dynamic Country to Cities AJAX Population in Trip Planner
    const countrySelect = document.getElementById("dest_country");
    const citySelect = document.getElementById("dest_cities");

    if (countrySelect && citySelect) {
        countrySelect.addEventListener("change", function () {
            const countryId = this.value;
            if (!countryId) return;

            citySelect.innerHTML = '<option value="">Loading cities...</option>';

            fetch(`/destinations/api/cities/?country_id=${countryId}`)
                .then(response => response.json())
                .then(data => {
                    citySelect.innerHTML = "";
                    if (data.cities && data.cities.length > 0) {
                        data.cities.forEach(city => {
                            const option = document.createElement("option");
                            option.value = city.id;
                            option.textContent = city.name;
                            citySelect.appendChild(option);
                        });
                    } else {
                        citySelect.innerHTML = '<option value="">No cities available</option>';
                    }
                })
                .catch(err => {
                    console.error("Error fetching cities:", err);
                    citySelect.innerHTML = '<option value="">Error loading cities</option>';
                });
        });
    }

    // 3. Dynamic Budget Display Sync
    const budgetInput = document.getElementById("total_budget");
    const budgetDisplay = document.getElementById("budget_display");

    if (budgetInput && budgetDisplay) {
        budgetInput.addEventListener("input", function () {
            budgetDisplay.textContent = parseFloat(this.value).toLocaleString();
        });
    }
});
