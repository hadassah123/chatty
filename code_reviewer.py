"""
Senior Software Engineer Code Reviewer
Analyzes code for correctness, security, performance, readability, and maintainability.
"""

import re
from typing import Dict, List, Tuple


class CodeReviewer:
    """Main code review engine supporting Python and JavaScript/TypeScript."""

    def __init__(self, language: str):
        """Initialize reviewer for specified language."""
        self.language = language.lower()
        if self.language not in ["python", "javascript", "typescript"]:
            raise ValueError(f"Unsupported language: {language}")
        if self.language == "typescript":
            self.language = "javascript"  # Treat as JavaScript for analysis

    def review(self, code: str) -> Dict:
        """
        Analyze code and produce a comprehensive review.

        Returns a dict with:
        - summary: Overview of code quality
        - major_issues: Critical problems
        - medium_issues: Maintainability/performance issues
        - minor_improvements: Style/best-practice suggestions
        - positive_observations: What was done well
        """
        major_issues = []
        medium_issues = []
        minor_improvements = []
        positive_observations = []

        if self.language == "python":
            major_issues, medium_issues, minor_improvements, positive_observations = (
                self._review_python(code)
            )
        else:  # javascript
            major_issues, medium_issues, minor_improvements, positive_observations = (
                self._review_javascript(code)
            )

        summary = self._generate_summary(
            code, major_issues, medium_issues, minor_improvements, positive_observations
        )

        return {
            "summary": summary,
            "major_issues": major_issues,
            "medium_issues": medium_issues,
            "minor_improvements": minor_improvements,
            "positive_observations": positive_observations,
        }

    def _review_python(self, code: str) -> Tuple[List, List, List, List]:
        """Review Python code."""
        major_issues = []
        medium_issues = []
        minor_improvements = []
        positive_observations = []

        lines = code.split("\n")

        # Check for SQL injection
        if "execute(" in code and '"' in code:
            if not re.search(r"(parameterized|prepared|execute\([^)]*%s)", code):
                major_issues.append(
                    {
                        "issue": "Potential SQL Injection",
                        "explanation": "Dynamic SQL queries with string concatenation detected. "
                        "Use parameterized queries to prevent SQL injection attacks.",
                        "impact": "Database compromise, data theft, unauthorized access",
                        "suggestion": "Use parameterized queries with ? or %s placeholders and "
                        "pass parameters separately to execute().",
                    }
                )

        # Check for hardcoded secrets
        if re.search(r'(password|secret|api_key|token)\s*=\s*["\']', code, re.IGNORECASE):
            major_issues.append(
                {
                    "issue": "Hardcoded Credentials",
                    "explanation": "API keys, passwords, or secrets appear to be hardcoded in source code.",
                    "impact": "Credentials exposed in version control, potential account compromise",
                    "suggestion": "Use environment variables, secrets manager, or .env files. "
                    "Never commit credentials to version control.",
                }
            )

        # Check for unhandled exceptions
        if "try:" in code and "except:" in code:
            if re.search(r"except\s*:", code):
                major_issues.append(
                    {
                        "issue": "Bare Except Clause",
                        "explanation": "Bare 'except:' catches all exceptions, including SystemExit and KeyboardInterrupt, "
                        "making debugging difficult.",
                        "impact": "Masks errors, makes code hard to debug, difficult to diagnose issues",
                        "suggestion": "Catch specific exceptions: 'except ValueError:' or 'except (TypeError, ValueError):'",
                    }
                )

        # Check for eval/exec usage
        if re.search(r"\b(eval|exec)\s*\(", code):
            major_issues.append(
                {
                    "issue": "Use of eval() or exec()",
                    "explanation": "eval() and exec() execute arbitrary code, creating major security vulnerabilities.",
                    "impact": "Remote code execution, complete system compromise",
                    "suggestion": "Avoid eval/exec entirely. Use safer alternatives like ast.literal_eval() for data "
                    "parsing or implement domain-specific logic.",
                }
            )

        # Check for missing type hints (medium)
        function_count = len(re.findall(r"def\s+\w+", code))
        type_hint_count = len(re.findall(r"def\s+\w+.*->", code))
        if function_count > 2 and type_hint_count == 0:
            medium_issues.append(
                {
                    "issue": "Missing Type Hints",
                    "explanation": f"Found {function_count} functions without type hints. "
                    "Type hints improve code clarity and enable better IDE support.",
                    "impact": "Reduced code clarity, harder IDE autocomplete, runtime type errors harder to catch",
                    "suggestion": "Add type hints to function parameters and return types. "
                    "Example: 'def process(name: str, count: int) -> bool:'",
                }
            )

        # Check for inconsistent indentation
        indents = re.findall(r"^( +)", "\n".join(lines), re.MULTILINE)
        if indents:
            indent_sizes = [len(i) for i in indents]
            if len(set(indent_sizes)) > 1 and not all(s % 4 == 0 for s in set(indent_sizes)):
                medium_issues.append(
                    {
                        "issue": "Inconsistent Indentation",
                        "explanation": "Mixed indentation sizes detected. Python requires consistent indentation.",
                        "impact": "Code harder to read, potential IndentationError exceptions",
                        "suggestion": "Use 4 spaces per indentation level consistently throughout.",
                    }
                )

        # Check for long functions (medium)
        if len(lines) > 50:
            avg_function_length = len(lines) / max(1, function_count)
            if avg_function_length > 30:
                medium_issues.append(
                    {
                        "issue": "Long Functions",
                        "explanation": "Functions are longer than 30 lines on average. "
                        "This reduces readability and testability.",
                        "impact": "Harder to test, understand, and maintain code",
                        "suggestion": "Refactor large functions into smaller, single-responsibility functions.",
                    }
                )

        # Check for naming conventions
        non_snake_case_vars = re.findall(r"[a-zA-Z_]\w*[A-Z]\w*\s*=", code)
        if non_snake_case_vars:
            minor_improvements.append(
                {
                    "issue": "Non-standard Variable Naming",
                    "explanation": "Variable names should use snake_case in Python, not camelCase.",
                    "impact": "Minor: Violates PEP 8 style guidelines, reduces consistency",
                    "suggestion": "Use snake_case for variables: 'user_name' instead of 'userName'",
                }
            )

        # Positive observations
        if "def " in code and function_count > 0:
            positive_observations.append(
                "Code is modularized with multiple functions, promoting reusability."
            )

        if re.search(r'""".*"""', code, re.DOTALL):
            positive_observations.append(
                "Docstrings present, good documentation practice."
            )

        if "import" in code:
            positive_observations.append("Proper use of imports detected.")

        return major_issues, medium_issues, minor_improvements, positive_observations

    def _review_javascript(self, code: str) -> Tuple[List, List, List, List]:
        """Review JavaScript/TypeScript code."""
        major_issues = []
        medium_issues = []
        minor_improvements = []
        positive_observations = []

        # Check for eval usage
        if re.search(r"\beval\s*\(", code):
            major_issues.append(
                {
                    "issue": "Use of eval()",
                    "explanation": "eval() executes arbitrary JavaScript code, creating XSS and injection vulnerabilities.",
                    "impact": "Remote code execution, XSS attacks, complete application compromise",
                    "suggestion": "Avoid eval() entirely. Use JSON.parse() for JSON data, Function() as last resort, "
                    "or implement domain-specific parsers.",
                }
            )

        # Check for innerHTML with user input
        if re.search(r"\.innerHTML\s*=", code):
            if re.search(
                r"\.innerHTML\s*=\s*(?!`[^$]*`)[^;]*(?:userInput|params|query|request)",
                code,
                re.IGNORECASE,
            ):
                major_issues.append(
                    {
                        "issue": "Potential XSS via innerHTML",
                        "explanation": "Using innerHTML with external input can lead to XSS attacks.",
                        "impact": "Session hijacking, credential theft, malware injection, defacement",
                        "suggestion": "Use textContent for text, or sanitize HTML using DOMPurify library. "
                        "Or use framework escaping (React, Vue, Angular escape by default).",
                    }
                )

        # Check for hardcoded secrets
        if re.search(r'(password|secret|api_key|token)\s*[=:]\s*["\']', code, re.IGNORECASE):
            major_issues.append(
                {
                    "issue": "Hardcoded Credentials",
                    "explanation": "API keys, passwords, or tokens are hardcoded in source code (visible in browser).",
                    "impact": "Credentials exposed in client-side code, account compromise, API abuse",
                    "suggestion": "Never store secrets in client-side code. Use backend API calls with secure cookies, "
                    "or environment variables for build-time secrets.",
                }
            )

        # Check for missing error handling
        if "fetch(" in code or ".then(" in code:
            if not re.search(r"\.catch\(|try\s*{", code):
                medium_issues.append(
                    {
                        "issue": "Missing Error Handling for Async Operations",
                        "explanation": "Promises or fetch() calls without .catch() or try-catch handlers.",
                        "impact": "Unhandled rejections, silent failures, poor user experience",
                        "suggestion": "Always handle promise rejections: 'fetch().then(...).catch(err => {...})' "
                        "or use async/await with try-catch.",
                    }
                )

        # Check for console.log in production
        if re.search(r"console\.(log|debug)", code):
            minor_improvements.append(
                {
                    "issue": "Debug Logging in Production Code",
                    "explanation": "console.log/debug statements left in code.",
                    "impact": "Minor: Exposes internal details, clutters output, can impact performance",
                    "suggestion": "Remove or use a proper logging library with levels. Use environment-based logging.",
                }
            )

        # Check for var usage (should use let/const)
        if re.search(r"\bvar\s+\w+", code):
            minor_improvements.append(
                {
                    "issue": "Use of 'var' Instead of 'let/const'",
                    "explanation": "'var' has confusing hoisting behavior. Modern JS uses 'let' and 'const'.",
                    "impact": "Scope issues, harder to debug, hoisting confusion",
                    "suggestion": "Replace 'var' with 'const' (default) or 'let' for reassignable variables.",
                }
            )

        # Check for function naming conventions
        if re.search(r"function\s+[A-Z]", code):
            minor_improvements.append(
                {
                    "issue": "Function Naming Convention",
                    "explanation": "Regular functions should be camelCase (lowercase first letter), "
                    "not PascalCase (which is for constructors/classes).",
                    "impact": "Minor: Violates conventions, can confuse developers",
                    "suggestion": "Use camelCase for functions: 'const handleClick = () => {}' "
                    "and PascalCase for classes/components.",
                }
            )

        # Positive observations
        if "async " in code or ".then(" in code:
            positive_observations.append(
                "Proper use of asynchronous patterns (Promises or async/await)."
            )

        if re.search(r"const\s+\w+|let\s+\w+", code):
            positive_observations.append("Modern variable declarations (const/let) used instead of var.")

        if re.search(r"//.*|/\*.*\*/", code, re.DOTALL):
            positive_observations.append("Code includes comments explaining logic.")

        return major_issues, medium_issues, minor_improvements, positive_observations

    def _generate_summary(
        self, code: str, major: List, medium: List, minor: List, positive: List
    ) -> str:
        """Generate a brief quality summary."""
        code_size = len(code)

        if major:
            severity = "critical issues"
        elif medium:
            severity = "maintainability concerns"
        else:
            severity = "few issues"

        if positive:
            quality = "generally solid"
        else:
            quality = "needs improvement"

        return (
            f"This {self.language.capitalize()} code ({code_size} chars) is {quality} with {severity}. "
            f"Review covers correctness, security, performance, readability, and maintainability."
        )
