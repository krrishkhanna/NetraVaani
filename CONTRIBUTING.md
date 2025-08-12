# Contributing to NetraVaani 🤝

Thank you for your interest in contributing to NetraVaani! This document provides guidelines and information for contributors.

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or higher
- Git
- Basic knowledge of computer vision and Python

### Development Setup

1. **Fork the repository**
   ```bash
   git clone https://github.com/yourusername/NetraVaani.git
   cd NetraVaani
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   pip install -e .[dev]  # Install development dependencies
   ```

## 📝 How to Contribute

### Reporting Bugs

- Use the [GitHub issue tracker](https://github.com/yourusername/NetraVaani/issues)
- Include a clear description of the bug
- Provide steps to reproduce the issue
- Include system information (OS, Python version, etc.)

### Suggesting Enhancements

- Use the [GitHub issue tracker](https://github.com/yourusername/NetraVaani/issues)
- Describe the enhancement clearly
- Explain why this enhancement would be useful
- Provide examples if possible

### Code Contributions

1. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**
   - Follow the coding style guidelines
   - Add tests for new functionality
   - Update documentation if needed

3. **Test your changes**
   ```bash
   python demo.py  # Test the main application
   pytest  # Run tests
   ```

4. **Commit your changes**
   ```bash
   git add .
   git commit -m "Add: brief description of your changes"
   ```

5. **Push and create a pull request**
   ```bash
   git push origin feature/your-feature-name
   ```

## 🎨 Coding Style

### Python Code

- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/) style guidelines
- Use meaningful variable and function names
- Add docstrings for all public functions and classes
- Keep functions small and focused

### Example

```python
def calculate_gesture_confidence(landmarks: List[Landmark]) -> float:
    """
    Calculate confidence score for gesture recognition.
    
    Args:
        landmarks: List of hand landmarks
        
    Returns:
        float: Confidence score between 0 and 1
    """
    # Implementation here
    pass
```

### Commit Messages

Use conventional commit format:

- `Add:` for new features
- `Fix:` for bug fixes
- `Update:` for improvements
- `Remove:` for deletions
- `Docs:` for documentation changes

Example: `Add: support for custom gesture patterns`

## 🧪 Testing

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src

# Run specific test file
pytest tests/test_gesture_recognizer.py
```

### Writing Tests

- Test files should be named `test_*.py`
- Place tests in the `tests/` directory
- Use descriptive test names
- Test both success and failure cases

Example:

```python
def test_gesture_recognition_fist():
    """Test that fist gesture is correctly recognized."""
    recognizer = GestureRecognizer(config)
    landmarks = create_fist_landmarks()
    result = recognizer.recognize(landmarks)
    assert result == "fist"
```

## 📚 Documentation

### Code Documentation

- Add docstrings to all public functions and classes
- Use Google or NumPy docstring format
- Include type hints for function parameters

### README Updates

- Update README.md for new features
- Add usage examples
- Update installation instructions if needed

## 🔧 Development Workflow

1. **Check existing issues** - Avoid duplicating work
2. **Create a feature branch** - Keep changes isolated
3. **Make small, focused commits** - Easier to review
4. **Test thoroughly** - Ensure your changes work
5. **Update documentation** - Help others understand your changes
6. **Submit a pull request** - Include clear description

## 🎯 Areas for Contribution

### High Priority

- [ ] Performance optimizations
- [ ] Additional gesture patterns
- [ ] Better error handling
- [ ] Unit test coverage
- [ ] Documentation improvements

### Medium Priority

- [ ] GUI improvements
- [ ] Configuration management
- [ ] Logging enhancements
- [ ] Cross-platform compatibility

### Low Priority

- [ ] Additional language support
- [ ] Plugin system
- [ ] Web interface
- [ ] Mobile app

## 🤝 Code Review Process

1. **Pull request submitted**
2. **Automated tests run**
3. **Code review by maintainers**
4. **Changes requested (if needed)**
5. **Approval and merge**

## 📞 Getting Help

- **GitHub Issues**: For bugs and feature requests
- **GitHub Discussions**: For questions and general discussion
- **Email**: your.email@example.com

## 📄 License

By contributing to NetraVaani, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to NetraVaani! 🎉 