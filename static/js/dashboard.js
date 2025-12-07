// Chart instances
let statusChart = null;
let priorityBarChart = null;
let themesChart = null;

// Chart.js default configuration
Chart.defaults.color = '#fff';
Chart.defaults.borderColor = 'rgba(255, 255, 255, 0.1)';

// Fetch and display email metrics
async function fetchEmailMetrics() {
    try {
        const response = await fetch('/api/emails');
        if (!response.ok) throw new Error('Failed to fetch email metrics');

        const data = await response.json();

        // Update metric cards
        document.getElementById('total-count').textContent = data.total_count;
        document.getElementById('arrived-count').textContent = data.arrived;
        document.getElementById('replied-count').textContent = data.replied;
        document.getElementById('pending-count').textContent = data.pending;

        // Show notification icon if there are pending emails
        if (data.pending > 0 && data.pending_emails) {
            showPendingNotification(data.pending_emails);
        }

        // Create status chart
        createStatusChart(data);
    } catch (error) {
        showError('Failed to load email metrics: ' + error.message);
    }
}

// Fetch and display priority data
async function fetchPriority() {
    try {
        const response = await fetch('/api/priority');
        if (!response.ok) throw new Error('Failed to fetch priority data');

        const data = await response.json();
        createPriorityBarChart(data);
    } catch (error) {
        showError('Failed to load priority data: ' + error.message);
    }
}

// Fetch and display user profile
async function fetchUserProfile() {
    try {
        const response = await fetch('/api/user-profile');
        if (!response.ok) throw new Error('Failed to fetch user profile');

        const data = await response.json();
        displayUserProfile(data);
    } catch (error) {
        showError('Failed to load user profile: ' + error.message);
    }
}

// Fetch and display themes
async function fetchThemes() {
    try {
        const response = await fetch('/api/themes');
        if (!response.ok) throw new Error('Failed to fetch themes');

        const data = await response.json();
        createThemesChart(data.themes);
    } catch (error) {
        showError('Failed to load themes: ' + error.message);
    }
}

// Fetch and display action items
async function fetchActionItems() {
    try {
        const response = await fetch('/api/action-items');
        if (!response.ok) throw new Error('Failed to fetch action items');

        const data = await response.json();
        displayActionItems(data.items);
    } catch (error) {
        showError('Failed to load action items: ' + error.message);
    }
}

// Create status distribution chart
function createStatusChart(data) {
    const ctx = document.getElementById('statusChart').getContext('2d');

    if (statusChart) {
        statusChart.destroy();
    }

    statusChart = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: ['Replied', 'Pending'],
            datasets: [{
                data: [data.replied, data.pending],
                backgroundColor: [
                    'rgba(75, 192, 192, 0.8)',
                    'rgba(255, 206, 86, 0.8)'
                ],
                borderColor: [
                    'rgba(75, 192, 192, 1)',
                    'rgba(255, 206, 86, 1)'
                ],
                borderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        padding: 15,
                        font: {
                            size: 14
                        }
                    }
                }
            }
        }
    });
}

// Create priority bar chart
function createPriorityBarChart(data) {
    const ctx = document.getElementById('priorityBarChart').getContext('2d');

    if (priorityBarChart) {
        priorityBarChart.destroy();
    }

    priorityBarChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: [
                'Urgent, Need Reply',
                'Important, Need Reply',
                'Not Urgent, Need Reply',
                'No Action Needed'
            ],
            datasets: [{
                label: 'Email Count',
                data: [
                    data.urgent_reply,
                    data.important_reply,
                    data.not_urgent_reply,
                    data.no_action
                ],
                backgroundColor: [
                    'rgba(255, 99, 132, 0.8)',
                    'rgba(255, 159, 64, 0.8)',
                    'rgba(255, 206, 86, 0.8)',
                    'rgba(75, 192, 192, 0.8)'
                ],
                borderColor: [
                    'rgba(255, 99, 132, 1)',
                    'rgba(255, 159, 64, 1)',
                    'rgba(255, 206, 86, 1)',
                    'rgba(75, 192, 192, 1)'
                ],
                borderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    display: false
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        stepSize: 1
                    }
                }
            }
        }
    });
}

// Create themes chart
function createThemesChart(themes) {
    const ctx = document.getElementById('themesChart').getContext('2d');

    if (themesChart) {
        themesChart.destroy();
    }

    const labels = themes.map(t => t.name.charAt(0).toUpperCase() + t.name.slice(1));
    const counts = themes.map(t => t.count);

    themesChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [{
                label: 'Email Count',
                data: counts,
                backgroundColor: 'rgba(153, 102, 255, 0.8)',
                borderColor: 'rgba(153, 102, 255, 1)',
                borderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    display: false
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        stepSize: 1
                    }
                }
            }
        }
    });
}

// Display action items
function displayActionItems(items) {
    const container = document.getElementById('action-items-list');

    if (items.length === 0) {
        container.innerHTML = '<p class="loading">No action items found</p>';
        return;
    }

    container.innerHTML = items.map(item => `
        <div class="action-item">
            <h4>${escapeHtml(item.subject)}</h4>
            <p class="reason">📌 ${escapeHtml(item.reason)}</p>
            <p class="body">${escapeHtml(item.body)}</p>
        </div>
    `).join('');
}

// Display user profile
function displayUserProfile(profile) {
    const container = document.querySelector('#user-profile .profile-content');

    container.innerHTML = `
        <div class="profile-compact-grid">
            <div class="profile-compact-item">
                <span class="profile-label">Name</span>
                <span class="profile-value">${escapeHtml(profile.name)}</span>
            </div>
            <div class="profile-compact-item">
                <span class="profile-label">Email</span>
                <span class="profile-value">${escapeHtml(profile.email)}</span>
            </div>
            <div class="profile-compact-item">
                <span class="profile-label">Company</span>
                <span class="profile-value">${escapeHtml(profile.company)}</span>
            </div>
        </div>
    `;
}

// Show pending notification with tooltip
function showPendingNotification(pendingEmails) {
    const pendingCard = document.querySelector('.metric-card:nth-child(4)');

    // Remove existing notification if any
    const existingNotification = pendingCard.querySelector('.notification-icon');
    if (existingNotification) {
        existingNotification.remove();
    }

    // Create notification icon
    const notificationIcon = document.createElement('div');
    notificationIcon.className = 'notification-icon';
    notificationIcon.innerHTML = '🔔';

    // Create tooltip
    const tooltip = document.createElement('div');
    tooltip.className = 'notification-tooltip';

    const tooltipContent = pendingEmails.map(email =>
        `<div class="tooltip-item">
            <strong>@${escapeHtml(email.username)}:</strong> ${escapeHtml(email.subject.substring(0, 40))}${email.subject.length > 40 ? '...' : ''}
        </div>`
    ).join('');

    tooltip.innerHTML = `
        <div class="tooltip-header">Pending (${pendingEmails.length})</div>
        <div class="tooltip-list">${tooltipContent}</div>
    `;

    notificationIcon.appendChild(tooltip);
    pendingCard.appendChild(notificationIcon);
}

// Show error message
function showError(message) {
    const errorCard = document.getElementById('error-message');
    const errorText = document.getElementById('error-text');

    errorText.textContent = message;
    errorCard.style.display = 'block';

    console.error(message);
}

// Escape HTML to prevent XSS
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// Initialize dashboard
async function initDashboard() {
    await Promise.all([
        fetchUserProfile(),
        fetchEmailMetrics(),
        fetchPriority(),
        fetchThemes(),
        fetchActionItems()
    ]);
}

// Load dashboard on page load
document.addEventListener('DOMContentLoaded', initDashboard);
