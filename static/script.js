// DOM Elements
const codeInput = document.getElementById('code-input');
const languageSelect = document.getElementById('language');
const reviewBtn = document.getElementById('review-btn');
const clearBtn = document.getElementById('clear-btn');
const resultsSection = document.getElementById('results-section');
const closeResultsBtn = document.getElementById('close-results-btn');
const loadingSpinner = document.getElementById('loading-spinner');
const errorMessage = document.getElementById('error-message');

// Event Listeners
reviewBtn.addEventListener('click', reviewCode);
clearBtn.addEventListener('click', clearInput);
closeResultsBtn.addEventListener('click', closeResults);
codeInput.addEventListener('keydown', handleKeyboardShortcut);

/**
 * Review code by sending it to the backend API
 */
async function reviewCode() {
    const code = codeInput.value.trim();
    const language = languageSelect.value;

    // Validation
    if (!code) {
        showError('Please paste some code to review.');
        return;
    }

    if (!language) {
        showError('Please select a language.');
        return;
    }

    // Show loading state
    showLoading(true);
    hideError();

    try {
        const response = await fetch('/api/review', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                code: code,
                language: language,
            }),
        });

        const data = await response.json();

        if (!response.ok) {
            showError(data.error || 'An error occurred during code review.');
            showLoading(false);
            return;
        }

        // Display results
        displayResults(data);
        showLoading(false);
    } catch (error) {
        showError(`Network error: ${error.message}`);
        showLoading(false);
    }
}

/**
 * Display review results in the UI
 */
function displayResults(reviewData) {
    // Clear previous results
    document.querySelectorAll('.review-box').forEach(box => {
        box.style.display = 'none';
    });

    // Summary
    const summaryText = document.getElementById('summary-text');
    summaryText.textContent = reviewData.summary;
    document.getElementById('summary-box').style.display = 'block';

    // Major Issues
    if (reviewData.major_issues && reviewData.major_issues.length > 0) {
        displayIssues(
            'major',
            reviewData.major_issues,
            document.getElementById('major-issues-list')
        );
        document.getElementById('major-issues-box').style.display = 'block';
    }

    // Medium Issues
    if (reviewData.medium_issues && reviewData.medium_issues.length > 0) {
        displayIssues(
            'medium',
            reviewData.medium_issues,
            document.getElementById('medium-issues-list')
        );
        document.getElementById('medium-issues-box').style.display = 'block';
    }

    // Minor Improvements
    if (reviewData.minor_improvements && reviewData.minor_improvements.length > 0) {
        displayIssues(
            'minor',
            reviewData.minor_improvements,
            document.getElementById('minor-issues-list')
        );
        document.getElementById('minor-issues-box').style.display = 'block';
    }

    // Positive Observations
    if (reviewData.positive_observations && reviewData.positive_observations.length > 0) {
        const positiveList = document.getElementById('positive-list');
        positiveList.innerHTML = '';

        reviewData.positive_observations.forEach(observation => {
            const item = document.createElement('div');
            item.className = 'positive-item';
            item.textContent = observation;
            positiveList.appendChild(item);
        });

        document.getElementById('positive-box').style.display = 'block';
    }

    // Show results section
    resultsSection.style.display = 'flex';
    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

/**
 * Display issues in a formatted list
 */
function displayIssues(severity, issues, container) {
    container.innerHTML = '';

    issues.forEach(issue => {
        const issueDiv = document.createElement('div');
        issueDiv.className = 'issue-item';

        let html = `<div class="issue-title">${escapeHtml(issue.issue)}</div>`;

        if (issue.explanation) {
            html += `
                <div class="issue-detail">
                    <span class="issue-detail-label">Explanation:</span>
                    <span class="issue-detail-text">${escapeHtml(issue.explanation)}</span>
                </div>
            `;
        }

        if (issue.impact) {
            html += `
                <div class="issue-detail">
                    <span class="issue-detail-label">Impact:</span>
                    <span class="issue-detail-text">${escapeHtml(issue.impact)}</span>
                </div>
            `;
        }

        if (issue.suggestion) {
            html += `
                <div class="issue-detail">
                    <span class="issue-detail-label">Suggestion:</span>
                    <span class="issue-detail-text">${escapeHtml(issue.suggestion)}</span>
                </div>
            `;
        }

        issueDiv.innerHTML = html;
        container.appendChild(issueDiv);
    });
}

/**
 * Show loading spinner
 */
function showLoading(show) {
    loadingSpinner.style.display = show ? 'flex' : 'none';
}

/**
 * Show error message
 */
function showError(message) {
    errorMessage.textContent = message;
    errorMessage.style.display = 'block';
}

/**
 * Hide error message
 */
function hideError() {
    errorMessage.style.display = 'none';
}

/**
 * Clear input
 */
function clearInput() {
    codeInput.value = '';
    codeInput.focus();
    closeResults();
}

/**
 * Close results section
 */
function closeResults() {
    resultsSection.style.display = 'none';
}

/**
 * Keyboard shortcut (Ctrl/Cmd + Enter to review)
 */
function handleKeyboardShortcut(e) {
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        reviewCode();
    }
}

/**
 * Escape HTML to prevent XSS
 */
function escapeHtml(text) {
    const map = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#039;',
    };
    return text.replace(/[&<>"']/g, char => map[char]);
}

// Focus code input on page load
window.addEventListener('load', () => {
    codeInput.focus();
});
