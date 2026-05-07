function addRow() {

    let row = `
        <tr>
            <td>
                <input type="text" placeholder="Course Name">
            </td>

            <td>
                <input type="number" placeholder="Credits">
            </td>

            <td>
                <select>
                    <option value="">Select</option>
                    <option>O</option>
                    <option>A</option>
                    <option>B+</option>
                    <option>B</option>
                    <option>C+</option>
                    <option>C</option>
                    <option>D+</option>
                    <option>D</option>
                    <option>F</option>
                </select>
            </td>
        </tr>
    `;

    document.getElementById("tableBody")
        .insertAdjacentHTML("beforeend", row);
}


function getCourses() {

    let rows = document.querySelectorAll("#tableBody tr");

    let courses = [];

    rows.forEach(row => {

        let inputs = row.querySelectorAll("input, select");

        courses.push({
            name: inputs[0].value,
            credits: parseFloat(inputs[1].value),
            grade: inputs[2].value
        });
    });

    return courses;
}


async function calculateSPI() {

    let response = await fetch("/calculate_spi", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            courses: getCourses()
        })
    });

    let data = await response.json();

    document.getElementById("spiResult")
        .innerText = `SPI = ${data.spi}`;
}


async function calculateCPI() {

    let response = await fetch("/calculate_cpi", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            previous_credits: document.getElementById("prevCredits").value,
            previous_cpi: document.getElementById("prevCPI").value,
            courses: getCourses()
        })
    });

    let data = await response.json();

    document.getElementById("cpiResult")
        .innerText = `New CPI = ${data.new_cpi}`;
}


async function predictGrade() {

    let response = await fetch("/predict_grade", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            target_spi: document.getElementById("targetSPI").value,
            courses: getCourses()
        })
    });

    let data = await response.json();

    let html = "";

    data.predictions.forEach(item => {

        html += `
            <p>
                ${item.course} :
                ${item.required_grade}
            </p>
        `;
    });

    document.getElementById("predictionResult")
        .innerHTML = html;
}


addRow();