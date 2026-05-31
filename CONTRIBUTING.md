# Contributing to NetDiag-CLI

Thank you for your interest in contributing to NetDiag-CLI! This document provides guidelines and instructions for contributing.

## 🌟 Ways to Contribute

- **Report Bugs**: Submit issues for any bugs you find
- **Suggest Features**: Share your ideas for new features
- **Submit Pull Requests**: Contribute code improvements
- **Improve Documentation**: Help make our docs better
- **Spread the Word**: Star the repo and share with others

## 🐛 Bug Reports

When reporting bugs, please include:

1. **Description**: Clear description of the bug
2. **Steps to Reproduce**: How to reproduce the issue
3. **Expected Behavior**: What you expected to happen
4. **Actual Behavior**: What actually happened
5. **Environment**: OS, Python version, package version
6. **Logs/Screenshots**: Any relevant output

## 💡 Feature Requests

For feature requests, please describe:

1. **The Problem**: What problem does this solve?
2. **Proposed Solution**: How would you like it to work?
3. **Alternatives**: Any alternative solutions you've considered?

## 🔧 Development Setup

```bash
# Clone the repository
git clone https://github.com/username/netdiag-cli.git
cd netdiag-cli

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/macOS
# or
venv\Scripts\activate  # Windows

# Install development dependencies
pip install -e ".[dev]"

# Run tests
python -m pytest tests/ -v

# Run linting
flake8 netdiag/
black --check netdiag/
```

## 📝 Commit Convention

We follow the [Angular Commit Convention](https://gist.github.com/stephenparish/9941e89d80e2bc58a153):

- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation changes
- `style:` - Code style changes (formatting, etc.)
- `refactor:` - Code refactoring
- `test:` - Adding or modifying tests
- `chore:` - Build process or auxiliary tool changes

**Examples:**
```
feat: add traceroute functionality
fix: resolve DNS timeout issue on Windows
docs: update installation instructions
test: add unit tests for port scanner
```

## 🔀 Pull Request Process

1. **Fork** the repository
2. **Create a branch** from `main`:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Make your changes** with clear commits
4. **Add tests** for new functionality
5. **Run tests** to ensure everything passes:
   ```bash
   python -m pytest tests/ -v
   ```
6. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```
7. **Open a Pull Request** with:
   - Clear title and description
   - Reference to any related issues
   - Screenshots for UI changes

## 📋 Code Style

- Follow PEP 8 guidelines
- Use meaningful variable and function names
- Add docstrings to all public functions and classes
- Keep functions focused and under 50 lines when possible
- Write tests for new code

## ✅ Code Review Checklist

Before submitting your PR, ensure:

- [ ] Code follows PEP 8 style
- [ ] All tests pass
- [ ] New code has tests
- [ ] Documentation is updated
- [ ] Commit messages follow convention
- [ ] No unnecessary files included

## 🙏 Thank You!

Your contributions make this project better for everyone. We appreciate your time and effort!

---

If you have any questions, feel free to open an issue or reach out to the maintainers.
