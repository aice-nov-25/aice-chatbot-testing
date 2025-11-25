# Chatbot Project - Testing & Quality Assurance

This version builds on the refactored architecture from `2-local-model` by adding **comprehensive testing infrastructure** and **quality assurance processes** to ensure code reliability and maintainability.

## Dependencies

This version enhances the testing capabilities with organized test structure:

- **[pytest](https://docs.pytest.org/)**: Enhanced configuration with test path specification and warning filters
- **Test Organization**: Dedicated `tests/` directory with comprehensive test coverage
- **Quality Assurance**: Automated testing for all major components

## New Features in This Version

### 🧪 Comprehensive Test Suite
- **tests/test_ai.py**: AI component testing with proper mocking of external dependencies
- **tests/test_integration.py**: Integration testing for complete application workflows  
- **Test Coverage**: All major functions and classes have corresponding test cases
- **Mocking Strategy**: Proper isolation of external dependencies (Ollama, Gemini, MCP)

### 📁 Organized Test Structure  
- **tests/ Directory**: Dedicated testing directory following Python conventions
- **pytest Configuration**: Enhanced pyproject.toml with test paths and warning suppression
- **Test Discovery**: Automatic test discovery and execution via pytest
- **Warning Management**: Configured filters to suppress deprecation warnings from dependencies

### 🔍 Quality Assurance Features
- **Dependency Mocking**: Tests run without requiring external services (Ollama, Docker, API keys)
- **Error Handling Tests**: Comprehensive testing of error scenarios and edge cases
- **Integration Testing**: End-to-end testing of complete user workflows
- **CI/CD Ready**: Test configuration suitable for continuous integration pipelines

## Project Structure
```
3-testing/
├── lib/                     # Production code modules
│   ├── __init__.py         
│   ├── ai.py               # AI models, chains, and MCP agents  
│   ├── config.py           # Configuration management
│   ├── model_providers.py  # Provider pattern for models
│   ├── ui.py               # UI component separation
│   └── utils.py            # Utilities
├── tests/                   # NEW: Comprehensive test suite
│   ├── test_ai.py          # AI component tests
│   └── test_integration.py # Integration tests
├── main.py                 # Main application
├── pyproject.toml          # Enhanced pytest configuration
└── .env                    # Environment variables
```

## Differences from 2-local-model

This version adds robust testing and quality assurance capabilities:

1. **✅ Test Infrastructure**: Complete pytest setup with organized test directory
2. **✅ Component Testing**: Unit tests for all major components (AI, UI, config, providers)
3. **✅ Integration Testing**: End-to-end workflow testing
4. **✅ Dependency Mocking**: Tests run in isolation without external service dependencies
5. **✅ Warning Management**: Clean test output with suppressed deprecation warnings
6. **✅ CI/CD Ready**: Test configuration suitable for automated testing pipelines

### Test Coverage Details

- **ModelRegistry Tests**: Configuration loading and model lookup functionality
- **Provider Tests**: Model provider instantiation and error handling
- **UI Component Tests**: Interface component functionality and state management  
- **Integration Tests**: Complete application workflows with mocked dependencies
- **Error Scenarios**: Comprehensive testing of edge cases and failure modes

### Technical Implementation Notes

- **Mock Strategy**: Uses unittest.mock for external dependency isolation
- **Test Configuration**: pytest.ini_options in pyproject.toml for consistent test execution
- **Warning Filters**: Suppresses known deprecation warnings from LangChain and WebSocket libraries
- **Test Discovery**: Automatic discovery of test files following pytest conventions
- **Isolated Testing**: Tests can run without Docker, Ollama, or API keys

This version demonstrates enterprise-grade testing practices ensuring code reliability, maintainability, and confidence in refactoring and feature additions.