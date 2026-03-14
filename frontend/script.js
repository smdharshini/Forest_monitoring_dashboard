async function loadForestData() {
    try {
        const response = await fetch("http://127.0.0.1:8000/forest-data");
        const data = await response.json();

        document.getElementById("region").innerText = data.region;
        document.getElementById("condition").innerText = data.forest_condition;
        document.getElementById("loss").innerText = data.forest_loss_km2 + " km²";
        document.getElementById("rate").innerText = data.degradation_rate;
        document.getElementById("status").innerText = data.status;

        const ctx = document.getElementById("forestChart").getContext("2d");

        new Chart(ctx, {
            type: "line",
            data: {
                labels: ["2018","2019","2020","2021","2022","2023"],
                datasets: [{
                    label: "Forest Loss (km²)",
                    data: [80,95,110,120,130,142],
                    borderColor: "green",
                    backgroundColor: "rgba(0,128,0,0.2)",
                    fill: true
                }]
            }
        });

    } catch (error) {
        console.error("API ERROR:", error);
    }
}

loadForestData();