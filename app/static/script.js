
const API_URL = window.location.origin;

let businessData = null;
let salesChart = null;
let productChart = null;


// -----------------------------
// PAGE NAVIGATION
// -----------------------------

const pageTitles = {
    dashboard: "Business Overview",
    analytics: "Detailed Analytics",
    assistant: "AI Business Assistant",
    reports: "Business Reports",
    settings: "Settings"
};

document.querySelectorAll(".nav-item[data-page]").forEach(button => {
    button.addEventListener("click", function () {
        const page = this.dataset.page;

        document.querySelectorAll(".nav-item").forEach(item => {
            item.classList.remove("active");
        });

        document.querySelectorAll(".page").forEach(section => {
            section.classList.remove("active");
        });

        document.getElementById(page).classList.add("active");
        this.classList.add("active");

        document.getElementById("pageTitle").textContent = pageTitles[page];
        document.getElementById("pageBreadcrumb").textContent = pageTitles[page];
    });
});


// -----------------------------
// CSV AND EXCEL UPLOAD
// -----------------------------

const fileInput = document.getElementById("fileInput");

fileInput.addEventListener("change", async () => {
    const file = fileInput.files[0];

    if (!file) return;

    const fileName = file.name.toLowerCase();

    if (!fileName.endsWith(".csv") && !fileName.endsWith(".xlsx")) {
        showUploadStatus("Please select a CSV or Excel (.xlsx) file.", true);
        fileInput.value = "";
        return;
    }

    const formData = new FormData();
    formData.append("file", file);

    showUploadStatus("Uploading and analysing your business data...");

    try {
        const response = await fetch(`${API_URL}/upload`, {
            method: "POST",
            body: formData
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Upload failed.");
        }

        businessData = result;

        updateDashboard(result);

        showUploadStatus("Your business data was analysed successfully!");

    } catch (error) {
        showUploadStatus(error.message, true);
    }

    fileInput.value = "";
});


function showUploadStatus(message, isError = false) {
    const element = document.getElementById("uploadStatus");

    element.textContent = message;
    element.style.color = isError ? "#f87171" : "#34d399";
}


// -----------------------------
// DASHBOARD UPDATE
// -----------------------------

function updateDashboard(data) {

    setText("totalSales", formatNumber(data.total_sales));
    setText("totalExpenses", formatNumber(data.total_expenses));
    setText("totalProfit", formatNumber(data.total_profit));
    setText("profitMargin", `${data.profit_margin}%`);

    const insights = data.business_insights || [];

    setText(
        "businessInsights",
        Array.isArray(insights) ? insights.join("\n\n") : insights
    );

    updateProductAnalytics(data);
    updateCharts(data);
}


function setText(id, value) {
    document.getElementById(id).textContent =
        value === undefined || value === null ? "—" : value;
}


function formatNumber(value) {
    if (value === undefined || value === null) return "—";

    return Number(value).toLocaleString("en-IN", {
        maximumFractionDigits: 2
    });
}


// -----------------------------
// PRODUCT ANALYTICS
// -----------------------------

function updateProductAnalytics(data) {

    const products = data.product_performance || [];

    setText("totalProducts", products.length);
    setText("bestProduct", data.most_profitable_product || "—");
    setText("worstProduct", data.least_profitable_product || "—");

    const table = document.getElementById("productTableBody");

    table.replaceChildren();

    if (!products.length) {
        const row = document.createElement("tr");
        const cell = document.createElement("td");

        cell.colSpan = 5;
        cell.className = "empty-state";
        cell.textContent = "No product data available.";

        row.appendChild(cell);
        table.appendChild(row);

        return;
    }

    products.forEach(product => {

        const row = document.createElement("tr");

        const values = [
            product.Product,
            formatNumber(product.Sales),
            formatNumber(product.Expenses),
            formatNumber(product.Profit),
            `${product.Profit_Margin}%`
        ];

        values.forEach(value => {
            const cell = document.createElement("td");
            cell.textContent = value;
            row.appendChild(cell);
        });

        table.appendChild(row);
    });
}


// -----------------------------
// CHARTS
// -----------------------------

function updateCharts(data) {

    const products = data.product_performance || [];

    if (salesChart) salesChart.destroy();
    if (productChart) productChart.destroy();

    salesChart = new Chart(
        document.getElementById("salesChart"),
        {
            type: "bar",
            data: {
                labels: ["Sales", "Expenses", "Profit"],
                datasets: [{
                    label: "Business Performance",
                    data: [
                        data.total_sales,
                        data.total_expenses,
                        data.total_profit
                    ],
                    backgroundColor: [
                        "#3b82f6",
                        "#f59e0b",
                        "#10b981"
                    ],
                    borderRadius: 7,
                    barThickness: 45
                }]
            },
            options: chartOptions()
        }
    );

    productChart = new Chart(
        document.getElementById("productChart"),
        {
            type: "doughnut",
            data: {
                labels: products.map(p => p.Product),
                datasets: [{
                    data: products.map(p => p.Profit),
                    backgroundColor: [
                        "#3b82f6",
                        "#8b5cf6",
                        "#10b981",
                        "#f59e0b",
                        "#ec4899",
                        "#06b6d4"
                    ],
                    borderWidth: 0
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: "bottom",
                        labels: {
                            color: "#cbd5e1",
                            padding: 18,
                            usePointStyle: true
                        }
                    }
                }
            }
        }
    );
}


function chartOptions() {
    return {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
            legend: {
                display: false
            }
        },
        scales: {
            x: {
                ticks: { color: "#94a3b8" },
                grid: { display: false }
            },
            y: {
                beginAtZero: true,
                ticks: { color: "#94a3b8" },
                grid: { color: "#26334a" }
            }
        }
    };
}


// -----------------------------
// AI CHAT
// -----------------------------

const questionForm = document.getElementById("questionForm");

questionForm.addEventListener("submit", async event => {
    event.preventDefault();

    const input = document.getElementById("questionInput");
    const question = input.value.trim();

    if (!question) return;

    if (!businessData) {
        addMessage(
            "Please upload a CSV or Excel file before asking questions.",
            "assistant"
        );
        return;
    }

    input.value = "";

    addMessage(question, "user");

    const button = document.getElementById("askButton");
    button.disabled = true;
    button.textContent = "Thinking...";

    const chatBox = document.getElementById("chatBox");
    const loading = document.createElement("div");

    loading.className = "message assistant-message typing-indicator";
    loading.textContent = "✧ AI is thinking...";

    chatBox.appendChild(loading);
    chatBox.scrollTop = chatBox.scrollHeight;

    try {
        const response = await fetch(`${API_URL}/ask`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ question })
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Unable to get an AI answer.");
        }

        addMessage(result.answer, "assistant");

    } catch (error) {
        addMessage(error.message, "assistant");

    } finally {
        loading.remove();
        button.disabled = false;
        button.textContent = "Send ↑";
    }
});


// -----------------------------
// CHAT MESSAGE DISPLAY
// -----------------------------

function addMessage(message, sender) {

    const chatBox = document.getElementById("chatBox");

    const element = document.createElement("div");

    element.className = sender === "user"
        ? "message user-message"
        : "message assistant-message";

    if (sender === "assistant" && window.marked && window.DOMPurify) {
        const formattedHTML = window.marked.parse(message);
        element.innerHTML = window.DOMPurify.sanitize(formattedHTML);
    } else {
        element.textContent = message;
    }

    chatBox.appendChild(element);
    chatBox.scrollTop = chatBox.scrollHeight;
}


// -----------------------------
// SUGGESTED QUESTIONS
// -----------------------------

document.querySelectorAll(".suggestion").forEach(button => {
    button.addEventListener("click", () => {

        document.getElementById("questionInput").value =
            button.dataset.question;

        questionForm.requestSubmit();
    });
});


// -----------------------------
// AI BUSINESS REPORT
// -----------------------------

document.getElementById("generateReportButton")
    .addEventListener("click", generateReport);


async function generateReport() {

    if (!businessData) {
        setText("reportStatus", "Please upload a CSV or Excel file first.");
        return;
    }

    const button = document.getElementById("generateReportButton");

    button.disabled = true;
    button.textContent = "Generating...";

    setText("reportStatus", "AI is analysing your business data...");

    try {
        const response = await fetch(`${API_URL}/report`, {
            method: "GET"
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(
                result.detail || "Report generation failed."
            );
        }

        const reportOutput = document.getElementById("reportOutput");

        if (window.marked && window.DOMPurify) {
            reportOutput.innerHTML = window.DOMPurify.sanitize(
                window.marked.parse(result.report)
            );
        } else {
            reportOutput.textContent = result.report;
        }

        setText("reportStatus", "Report generated successfully.");

    } catch (error) {
        setText("reportStatus", error.message);

    } finally {
        button.disabled = false;
        button.textContent = "✧ Generate Report";
    }
}


// -----------------------------
// COPY REPORT
// -----------------------------

document.getElementById("copyReportButton")
    .addEventListener("click", async () => {

        const report = document.getElementById("reportOutput").textContent;

        if (!report || report.startsWith("Your generated")) {
            setText("reportStatus", "Generate a report first.");
            return;
        }

        try {
            await navigator.clipboard.writeText(report);
            setText("reportStatus", "Report copied successfully!");

        } catch {
            setText("reportStatus", "Could not copy the report.");
        }
    });
