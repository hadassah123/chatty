# 👨‍💼 Senior Code Reviewer

A professional-grade code review web application that analyzes Python, JavaScript, and TypeScript code for correctness, security, performance, readability, and maintainability.

## Features

✅ **Multi-Language Support**: Review Python, JavaScript, and TypeScript code
✅ **Comprehensive Analysis**: Checks for:
   - Correctness & Logic Errors
   - Security Vulnerabilities (SQL Injection, XSS, Hardcoded Secrets, etc.)
   - Performance Issues
   - Readability & Naming Conventions
   - Maintainability & Best Practices

✅ **Structured Output**: Clear categorization of issues by severity:
   - **Major Issues** (High Priority) - Critical bugs and security vulnerabilities
   - **Medium Issues** - Maintainability and performance concerns
   - **Minor Improvements** - Best practice suggestions
   - **Positive Observations** - What was done well

✅ **Web-Based UI**: Clean, responsive interface for easy code review
✅ **Real-Time Feedback**: Instant analysis results

## Tech Stack

- **Backend**: Python 3.x, Flask, Flask-CORS
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Architecture**: REST API

## Installation

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Setup

1. **Clone or navigate to the project directory**
   ```bash
   cd chatty
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - **Windows:**
     ```bash
     venv\Scripts\activate
     ```
   - **macOS/Linux:**
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. **Start the Flask server**
   ```bash
   python app.py
   ```

2. **Open your browser**
   - Navigate to `http://127.0.0.1:5000`

3. **Use the reviewer**
   - Select the programming language
   - Paste your code
   - Click "Review Code" or press `Ctrl+Enter`
   - Review the comprehensive analysis

## API Endpoint

### POST `/api/review`

**Request:**
```json
{
  "code": "your code here",
  "language": "python|javascript|typescript"
}
```

**Response:**
```json
{
  "summary": "Overview of code quality...",
  "major_issues": [
    {
      "issue": "Issue Title",
      "explanation": "What is wrong",
      "impact": "What could go wrong",
      "suggestion": "How to fix it"
    }
  ],
  "medium_issues": [...],
  "minor_improvements": [...],
  "positive_observations": [...]
}
```

## Code Review Criteria

### Python Reviews
- SQL Injection vulnerabilities
- Hardcoded credentials
- Exception handling (bare except clauses)
- Use of eval/exec
- Type hints
- Indentation consistency
- Function length
- Naming conventions (PEP 8)

### JavaScript/TypeScript Reviews
- XSS vulnerabilities (eval, innerHTML)
- Hardcoded credentials
- Missing error handling for async operations
- Console logging
- Variable declarations (var vs let/const)
- Function naming conventions
- Promise rejection handling

## Project Structure

```
chatty/
├── app.py                 # Flask application
├── code_reviewer.py       # Core review logic
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Web UI
└── static/
    ├── style.css         # Styling
    └── script.js         # Frontend logic
```

## Example Usage

### Python Code
```python
def process(user_input):
    query = "SELECT * FROM users WHERE id = " + user_input  # SQL injection!
    db.execute(query)
```

**Review Result**: Detects SQL injection vulnerability, suggests parameterized queries

### JavaScript Code
```javascript
var name = userInput;
document.getElementById("output").innerHTML = name;  // XSS vulnerability!
```

**Review Result**: Detects XSS risk, suggests safer alternatives

## Keyboard Shortcuts

- `Ctrl/Cmd + Enter`: Review code
- Click "Clear" button to reset input

## Limitations

- Analysis is pattern-based, not a full AST or type-checker
- Cannot catch all edge cases
- Should be used as one tool among many (linters, type checkers, manual review)
- Network-dependent (requires backend to be running)

## Future Enhancements

- [ ] Support for more languages (Go, Rust, Java, C#, etc.)
- [ ] Code metrics and complexity analysis
- [ ] Integration with GitHub/GitLab
- [ ] Custom rule creation
- [ ] Performance benchmarking
- [ ] Code formatting suggestions
- [ ] Multi-file project analysis

## Author

Created as a professional code review tool for developers.

## License

MIT License

---

**Get started**: Run `python app.py` and open `http://127.0.0.1:5000` in your browser!
