const API =
"https://ads67rglmh.execute-api.us-east-1.amazonaws.com/sensor-data";

async function loadData() {

    const response = await fetch(API);

    const data = await response.json();

    document.getElementById("temp").innerHTML =
        data[0].temperature + " °C";

    document.getElementById("humidity").innerHTML =
        data[0].humidity + " %";

    document.getElementById("lastUpdated").innerHTML =
        "Updated: " + new Date().toLocaleTimeString();

    let table = "";

    data.forEach(sensor => {

        table += `
        <tr>
            <td>${sensor.device_id}</td>
            <td>${sensor.temperature} °C</td>
            <td>${sensor.humidity} %</td>
            <td>${sensor.timestamp}</td>
        </tr>
        `;

    });

    document.querySelector("#sensorTable tbody").innerHTML = table;

}

loadData();

setInterval(loadData,5000);