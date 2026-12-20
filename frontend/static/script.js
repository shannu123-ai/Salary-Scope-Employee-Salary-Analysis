const formatSalary = (value) => {
    return Number(value).toLocaleString("en-IN", {
        maximumFractionDigits: 2
    });
};

// LOAD OVERVIEW CARDS
async function loadSummary() {
    try {
        const response = await fetch("/api/summary");
        const data = await response.json();

        document.getElementById("totalEmployees").textContent =
            data.total_employees.toLocaleString("en-IN");

        document.getElementById("averageSalary").textContent =
            formatSalary(data.average_salary);

        document.getElementById("maximumSalary").textContent =
            formatSalary(data.maximum_salary);

        document.getElementById("averageExperience").textContent =
            data.average_experience + " Years";

    } catch (error) {
        console.error("Summary loading error:", error);
    }
}


// LOAD DEPARTMENT CHART
async function loadDepartmentChart() {
    try {
        const response = await fetch("/api/departments");
        const data = await response.json();

        const labels = data.map(item => item.Department);
        const salaries = data.map(item => item.average_salary);

        new Chart(document.getElementById("departmentChart"), {
            type: "bar",
            data: {
                labels: labels,
                datasets: [{
                    label: "Average Salary",
                    data: salaries,
                    backgroundColor: [
                        "#a78bfa",
                        "#ec8bd5",
                        "#8b9cfb",
                        "#c4a7fa",
                        "#f0a6d9",
                        "#9b8bc9"
                    ],
                    borderRadius: 8,
                    borderSkipped: false
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        labels: { color: "#f5f0ff" }
                    }
                },
                scales: {
                    x: {
                        ticks: { color: "#c9bddb" },
                        grid: { display: false }
                    },
                    y: {
                        beginAtZero: true,
                        ticks: {
                            color: "#c9bddb",
                            callback: value => formatSalary(value)
                        },
                        grid: { color: "rgba(255,255,255,0.08)" }
                    }
                }
            }
        });

    } catch (error) {
        console.error("Department chart error:", error);
    }
}


// LOAD DESIGNATION CHART
async function loadDesignationChart() {
    try {
        const response = await fetch("/api/designations");
        const data = await response.json();

        const labels = data.map(item => item.Job_Title);
        const salaries = data.map(item => item.average_salary);

        new Chart(document.getElementById("designationChart"), {
            type: "doughnut",
            data: {
                labels: labels,
                datasets: [{
                    label: "Average Salary",
                    data: salaries,
                    backgroundColor: [
                        "#a78bfa",
                        "#ec8bd5",
                        "#8b9cfb",
                        "#c4a7fa",
                        "#f0a6d9"
                    ],
                    borderColor: "#201831",
                    borderWidth: 3
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: "bottom",
                        labels: {
                            color: "#f5f0ff",
                            padding: 20
                        }
                    }
                }
            }
        });

    } catch (error) {
        console.error("Designation chart error:", error);
    }
}


// LOAD EMPLOYEE TABLE
let employeeRecords = [];

async function loadEmployees() {
    try {
        const response = await fetch("/api/employees");
        employeeRecords = await response.json();
        displayEmployees(employeeRecords);

    } catch (error) {
        console.error("Employee loading error:", error);
    }
}


// DISPLAY EMPLOYEES
function displayEmployees(records) {
    const table = document.getElementById("employeeTable");

    if (records.length === 0) {
        table.innerHTML =
            '<tr><td colspan="6">No employees found.</td></tr>';
        return;
    }

    table.innerHTML = records.map(employee => `
        <tr>
            <td>${employee.Employee_ID}</td>
            <td>${employee.Name}</td>
            <td>${employee.Department}</td>
            <td>${employee.Job_Title}</td>
            <td>${employee.Experience_Years} Years</td>
            <td>${formatSalary(employee.Salary)}</td>
        </tr>
    `).join("");
}


// SEARCH EMPLOYEES
document.getElementById("searchInput").addEventListener("input", function () {
    const searchValue = this.value.toLowerCase();

    const filteredRecords = employeeRecords.filter(employee =>
        String(employee.Employee_ID).includes(searchValue) ||
        employee.Name.toLowerCase().includes(searchValue) ||
        employee.Department.toLowerCase().includes(searchValue) ||
        employee.Job_Title.toLowerCase().includes(searchValue)
    );

    displayEmployees(filteredRecords);
});


// INITIALIZE DASHBOARD
loadSummary();
loadDepartmentChart();
loadDesignationChart();
loadEmployees();
