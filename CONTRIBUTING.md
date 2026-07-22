# Contributing to StudyMate

Thank you for your interest in contributing to StudyMate! This document provides guidelines and information for contributors.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [Contributing Guidelines](#contributing-guidelines)
- [Pull Request Process](#pull-request-process)
- [Coding Standards](#coding-standards)
- [Testing](#testing)
- [Documentation](#documentation)

## Code of Conduct

We expect all contributors to follow our code of conduct:
- Be respectful and inclusive
- Use welcoming and inclusive language
- Be collaborative
- Focus on what is best for the community
- Show empathy towards other contributors

## Getting Started

1. Fork the repository
2. Clone your fork locally
3. Set up the development environment
4. Create a new branch for your feature or bug fix
5. Make your changes
6. Test your changes thoroughly
7. Submit a pull request

## Development Setup

### Prerequisites

- Python 3.11 or higher
- Node.js 18+
- PostgreSQL (for database)
- Redis (for caching)

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/studymate.git
cd studymate

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -e ".[dev]"

# Install frontend dependencies
cd web
npm install
cd ..

# Set up environment variables
cp .env.example .env
# Edit .env with your configuration

# Initialize the application
studymate init

# Start the development server
studymate start
```

## Contributing Guidelines

### Types of Contributions

We welcome various types of contributions:

1. **Bug Fixes**: Fix existing issues
2. **New Features**: Add new functionality
3. **Documentation**: Improve or add documentation
4. **Tests**: Add or improve test coverage
5. **Refactoring**: Improve code quality without changing functionality
6. **Performance**: Optimize existing code

### Finding Issues to Work On

- Check the [Issue Tracker](https://github.com/yourusername/studymate/issues)
- Look for issues labeled `good first issue` for beginners
- Look for issues labeled `help wanted` for more experienced contributors

### Creating Issues

When creating new issues, please:
- Use a clear and descriptive title
- Provide a detailed description of the issue
- Include steps to reproduce if applicable
- Add relevant labels

## Pull Request Process

1. **Create a Feature Branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make Your Changes**
   - Follow coding standards
   - Add tests for new functionality
   - Update documentation as needed

3. **Commit Your Changes**
   ```bash
   git commit -m "Add: Brief description of changes"
   ```

4. **Push to Your Fork**
   ```bash
   git push origin feature/your-feature-name
   ```

5. **Create a Pull Request**
   - Provide a clear description of the changes
   - Reference any related issues
   - Ensure all tests pass
   - Request review from maintainers

### Commit Message Guidelines

Use the following format:
```
Type: Brief description

Detailed description (optional)

Fixes #issue-number
```

Types:
- `Add`: New feature or functionality
- `Fix`: Bug fix
- `Update`: Enhancement to existing feature
- `Remove`: Removing code or files
- `Refactor`: Code refactoring
- `Docs`: Documentation changes
- `Test`: Adding or updating tests
- `Chore`: Maintenance tasks

## Coding Standards

### Python

- Follow PEP 8 style guide
- Use type hints where appropriate
- Write docstrings for all public functions and classes
- Keep functions focused and concise
- Use meaningful variable and function names

### TypeScript/React

- Follow the project's ESLint configuration
- Use functional components with hooks
- Write TypeScript types for props and state
- Use meaningful component and variable names
- Keep components small and focused

### General

- Write clean, readable code
- Add comments for complex logic
- Avoid magic numbers and strings
- Use constants for configuration values
- Handle errors gracefully

## Testing

### Running Tests

```bash
# Run Python tests
pytest tests/

# Run frontend tests
cd web
npm test

# Run linting
ruff check .
npm run lint
```

### Writing Tests

- Write unit tests for new functions
- Write integration tests for new features
- Aim for good test coverage
- Test edge cases and error conditions
- Use descriptive test names

## Documentation

### Types of Documentation

1. **Code Documentation**: Docstrings and comments
2. **API Documentation**: Endpoint descriptions and examples
3. **User Guides**: How-to guides for users
4. **Developer Guides**: Architecture and development documentation

### Writing Documentation

- Use clear and concise language
- Provide examples where helpful
- Keep documentation up-to-date
- Use proper Markdown formatting
- Include diagrams when helpful

## Getting Help

If you need help with contributing:
- Check existing documentation
- Search for similar issues
- Ask in discussions
- Contact maintainers

## License

By contributing to StudyMate, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to StudyMate! Your help is appreciated.
