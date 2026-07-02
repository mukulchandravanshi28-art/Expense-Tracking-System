# Contributing Guidelines

Thank you for considering contributing to this project! We welcome contributions from the community and aim to make the process as smooth as possible. Please read the following guidelines before getting started.

---

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How to Contribute](#how-to-contribute)
  - [Reporting Bugs](#reporting-bugs)
  - [Suggesting Enhancements](#suggesting-enhancements)
  - [Submitting Pull Requests](#submitting-pull-requests)
- [Development Setup](#development-setup)
- [Code Style](#code-style)
- [Commit Messages](#commit-messages)
- [Pull Request Process](#pull-request-process)
- [License](#license)

---

## Code of Conduct

Please note that this project adheres to the [Contributor Covenant Code of Conduct](CODE_OF_CONDUCT.md). By participating, you are expected to uphold this code.

---

## How to Contribute

### Reporting Bugs

1. Search the existing issues to see if the bug has already been reported.
2. If not, open a new issue with the following information:
   - A clear and descriptive title.
   - Steps to reproduce the bug.
   - Expected and actual behavior.
   - Screenshots or logs, if applicable.

### Suggesting Enhancements

1. Check the issue tracker to ensure the enhancement hasn't been suggested already.
2. Open a new issue with a concise description of the proposed change and the problem it solves.

### Submitting Pull Requests

1. Fork the repository and clone your fork locally.
2. Create a new branch for your work:
   ```bash
   git checkout -b <feature-or-fix-name>
   ```
3. Make your changes, ensuring they follow the code style guidelines below.
4. Write tests for new functionality or bug fixes.
5. Ensure all tests pass:
   ```bash
   npm test   # or the appropriate test command for the project
   ```
6. Commit your changes following the commit message guidelines.
7. Push your branch to your fork:
   ```bash
   git push origin <feature-or-fix-name>
   ```
8. Open a pull request against the `main` branch of the original repository.

---

## Development Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/<owner>/<repo>.git
   cd <repo>
   ```
2. Install dependencies:
   ```bash
   npm install   # or pip install -r requirements.txt, etc.
   ```
3. Set up any required environment variables as described in the project's README.
4. Run the test suite to ensure everything is working before you start:
   ```bash
   npm test   # adjust for your project's test runner
   ```

---

## Code Style

- Follow the existing style of the codebase. If the project uses a linter (e.g., ESLint, flake8, Prettier), run it before committing.
- Use **4 spaces** for indentation (or tabs if the project uses tabs).
- Keep line length under **100 characters** where possible.
- Use descriptive variable and function names.
- Add comments where the intent is not obvious.
- Ensure new code includes appropriate type annotations if the project uses TypeScript, MyPy, etc.

---

## Commit Messages

- Use the present tense and imperative mood (e.g., "Add feature X", "Fix bug Y").
- Keep the subject line under 50 characters.
- Separate the subject from the body with a blank line.
- Provide a concise description of *what* and *why* in the body, if needed.

Example:
```
Add support for custom user avatars

Implemented a new Avatar component that accepts a URL prop and falls back to a default image. Updated tests accordingly.
```

---

## Pull Request Process

1. **Scope** – PRs should be focused on a single change (feature, bug fix, documentation, etc.).
2. **Tests** – Include unit/integration tests for new code. Existing tests must continue to pass.
3. **Documentation** – Update README, API docs, or other relevant docs when applicable.
4. **Review** – Request review from at least one maintainer. Address feedback promptly.
5. **CI** – All CI checks must pass before merging.
6. **Squash & Merge** – Use squash merging to keep a clean history, unless otherwise discussed.

---

## License

By contributing, you agree that your contributions will be licensed under the same license as the project.

---

Thank you for helping improve this project! 🎉
