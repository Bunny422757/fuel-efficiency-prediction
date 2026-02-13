# Contributing to Fuel Efficiency Predictor

First off, thank you for considering contributing to the Fuel Efficiency Predictor! It's people like you that make this project better.

## Code of Conduct

This project and everyone participating in it is governed by our Code of Conduct. By participating, you are expected to uphold this code.

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the existing issues to avoid duplicates. When you create a bug report, include as many details as possible:

- **Use a clear and descriptive title**
- **Describe the exact steps to reproduce the problem**
- **Provide specific examples**
- **Describe the behavior you observed and what you expected**
- **Include screenshots if possible**
- **Include your environment details** (OS, Python version, etc.)

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion:

- **Use a clear and descriptive title**
- **Provide a detailed description of the suggested enhancement**
- **Explain why this enhancement would be useful**
- **List any examples of where this enhancement exists elsewhere**

### Pull Requests

1. Fork the repository
2. Create a new branch from `main`:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. Make your changes
4. Test your changes thoroughly
5. Commit your changes:
   ```bash
   git commit -m "Add: brief description of your changes"
   ```
6. Push to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```
7. Open a Pull Request

### Commit Message Guidelines

- Use the present tense ("Add feature" not "Added feature")
- Use the imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit the first line to 72 characters or less
- Reference issues and pull requests liberally after the first line

Examples:
- `Add: new feature for calculating fuel costs`
- `Fix: bug in MPG calculation for European vehicles`
- `Update: README with installation instructions`
- `Refactor: improve code structure in predictor module`

## Development Setup

1. Clone your fork:
   ```bash
   git clone https://github.com/your-username/fuel-efficiency-predictor.git
   cd fuel-efficiency-predictor
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:
   ```bash
   streamlit run fuel_efficiency_app.py
   ```

## Style Guide

### Python Style Guide

- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Use meaningful variable and function names
- Add comments for complex logic
- Keep functions small and focused
- Use type hints where applicable

### Code Formatting

- Use 4 spaces for indentation
- Maximum line length: 100 characters
- Use docstrings for functions and classes

Example:
```python
def predict_fuel_efficiency(features: np.ndarray) -> float:
    """
    Predict fuel efficiency based on vehicle features.
    
    Args:
        features: Array of vehicle specifications
        
    Returns:
        Predicted MPG value
    """
    scaled_features = scaler.transform(features)
    return model.predict(scaled_features)[0]
```

## Testing

Before submitting a pull request:

1. Test the application manually
2. Verify all features work as expected
3. Check for any console errors
4. Test on different screen sizes (if UI changes)

## Documentation

- Update the README.md if you change functionality
- Add comments to your code
- Update docstrings if you modify functions

## Questions?

Feel free to open an issue with the label `question` if you have any questions about contributing.

Thank you for your contributions! 🎉
