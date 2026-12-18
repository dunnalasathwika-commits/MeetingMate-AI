// MeetingMate AI - Frontend connection

function escapeHTML(value) {
    return String(value).replace(/[&<>"']/g, char => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[char]);
}

let meetings = [];
let tasks = [];

function updateDashboard() {
    document.getElementById("meetingCount").textContent = meetings.length;
    document.getElementById("taskCount").textContent =
        tasks.filter(task => !task.done).length;

    const today = new Date().toISOString().split("T")[0];

    document.getElementById("upcomingCount").textContent =
        meetings.filter(m => m.date >= today).length;
}

async function saveMeeting() {
    const title = document.getElementById("title").value.trim();
    const client = document.getElementById("client").value.trim();
    const date = document.getElementById("date").value;
    const notes = document.getElementById("notes").value.trim();

    if (!client || !notes) {
        alert("Please enter the client name and meeting notes.");
        return;
    }

    const button = document.querySelector(
        'button[onclick="saveMeeting()"]'
    );

    button.disabled = true;
    button.textContent = "Saving...";

    try {
        const response = await fetch("/save", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                contact: client,
                notes: `Meeting: ${title}\nDate: ${date}\nNotes: ${notes}`
            })
        });

        const data = await response.json();

        if (!response.ok || !data.success) {
            throw new Error(data.error || "Could not save meeting.");
        }

        meetings.push({ title, client, date, notes });
        renderMeetings();
        updateDashboard();

        alert(data.result || "Meeting saved successfully!");

        document.getElementById("title").value = "";
        document.getElementById("client").value = "";
        document.getElementById("date").value = "";
        document.getElementById("notes").value = "";

    } catch (error) {
        alert("Error: " + error.message);
    } finally {
        button.disabled = false;
        button.textContent = "Save Meeting";
    }
}

function renderMeetings() {
    const list = document.getElementById("meetingList");

    if (meetings.length === 0) {
        list.innerHTML = "<p>No meetings saved yet.</p>";
        return;
    }

    list.innerHTML = meetings.map(meeting => `
        <div class="card">
            <h3>${escapeHTML(meeting.title || "Meeting")}</h3>
            <p>Client: ${escapeHTML(meeting.client)}</p>
            <p>Date: ${escapeHTML(meeting.date || "Not specified")}</p>
            <p>${escapeHTML(meeting.notes)}</p>
        </div>
    `).join("");
}

async function generateSummary() {
    const client = document.getElementById("client").value.trim();
    const title = document.getElementById("title").value.trim();
    const date = document.getElementById("date").value;
    const notes = document.getElementById("notes").value.trim();

    if (!client || (!title && !notes)) {
        alert("Enter a client name and meeting title or notes first.");
        return;
    }

    const summary = document.getElementById("summary");
    summary.textContent = "MeetingMate AI is preparing your meeting brief...";

    try {
        const response = await fetch("/prepare", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                contact: client,
                agenda: `Meeting: ${title}\nDate: ${date}\nAgenda and notes: ${notes}`
            })
        });

        const data = await response.json();

        if (!response.ok || !data.success) {
            throw new Error(data.error || "AI preparation failed.");
        }

        summary.textContent = data.result;

    } catch (error) {
        summary.textContent = "Error: " + error.message;
    }
}

function addTask() {
    const input = document.getElementById("taskText");
    const text = input.value.trim();

    if (!text) {
        alert("Enter a task first.");
        return;
    }

    tasks.push({ text, done: false });
    input.value = "";
    renderTasks();
    updateDashboard();
}

function renderTasks() {
    const list = document.getElementById("taskList");

    list.innerHTML = tasks.map((task, index) => `
        <li>
            <label>
                <input type="checkbox"
                    ${task.done ? "checked" : ""}
                    onchange="toggleTask(${index})">
                ${escapeHTML(task.text)}
            </label>
        </li>
    `).join("");
}

function toggleTask(index) {
    tasks[index].done = !tasks[index].done;
    renderTasks();
    updateDashboard();
}

document.getElementById("darkModeBtn").addEventListener("click", () => {
    document.body.classList.toggle("dark-mode");
});

document.getElementById("search").addEventListener("input", event => {
    const query = event.target.value.toLowerCase();

    document.querySelectorAll("#meetingList .card").forEach(card => {
        card.style.display = card.textContent.toLowerCase().includes(query)
            ? ""
            : "none";
    });
});

renderMeetings();
renderTasks();
updateDashboard();