# Contributing to Spectra

Thank you for your interest in contributing to Spectra! This document provides guidelines and instructions for contributing.

## Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/YOUR_USERNAME/Spectra.git
   cd Spectra
   ```
3. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   pip install pytest flake8 black pre-commit
   ```
5. **Install pre-commit hooks**:
   ```bash
   pre-commit install
   ```

## Development Workflow

1. **Create a branch** for your feature/fix:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes** following the code style guidelines

3. **Run tests** to ensure everything works:
   ```bash
   python -m pytest tests/
   ```

4. **Format your code**:
   ```bash
   black .
   flake8 .
   ```

5. **Commit your changes**:
   ```bash
   git add .
   git commit -m "Description of your changes"
   ```

6. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

7. **Create a Pull Request** on GitHub

## Code Style

- Follow [PEP 8](https://pep8.org/) style guidelines
- Use [Black](https://black.readthedocs.io/) for code formatting (max line length: 100)
- Add docstrings to functions and classes
- Write meaningful commit messages

## Testing

- Add tests for new features
- Ensure existing tests pass
- Run tests with: `python -m pytest tests/ -v`

## Pull Request Guidelines

- **Clear description**: Explain what your PR does and why
- **Reference issues**: Link related issues (e.g., "Fixes #123")
- **Small PRs**: Keep changes focused and manageable
- **Tests**: Include tests for new functionality
- **Documentation**: Update README or docs if needed

## Reporting Bugs

When reporting bugs, please include:
- **Description**: Clear description of the issue
- **Steps to reproduce**: How to trigger the bug
- **Expected behavior**: What should happen
- **Actual behavior**: What actually happens
- **Environment**: OS, Python version, dependencies versions
- **Logs/Screenshots**: Any relevant error messages or screenshots

## Feature Requests

We welcome feature requests! Please:
- Check if the feature has already been requested
- Clearly describe the feature and its use case
- Explain why it would be valuable to users

## Questions?

Feel free to open an issue for questions or discussions!

## License

By contributing, you agree that your contributions will be licensed under the same license as the project.
