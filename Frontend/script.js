async function predictResult() {

    const study_hours = document.getElementById("study_hours").value;
    const attendance = document.getElementById("attendance").value;
    const assignment_completion = document.getElementById("assignment_completion").value;

    const response = await fetch("http://127.0.0.1:8000/V1/predict", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            study_hours_per_day: Number(study_hours),
            attendance_percentage: Number(attendance),
            assignment_completion_percentage: Number(assignment_completion)
        })

    });

    const data = await response.json();

    document.getElementById("result").innerText =
        `prediction: ${data.prediction}`;
}