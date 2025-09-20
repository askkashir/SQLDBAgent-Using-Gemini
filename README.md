# LangChain Gemini SQL Agent

[![CI](https://github.com/your-username/langchain-gemini-sql-agent/workflows/CI/badge.svg)](https://github.com/your-username/langchain-gemini-sql-agent/actions)
[![PyPI version](https://badge.fury.io/py/langchain-gemini-sql-agent.svg)](https://badge.fury.io/py/langchain-gemini-sql-agent)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Security](https://img.shields.io/badge/security-hardened-green.svg)](SECURITY.md)

A secure, enterprise-grade SQL agent that converts natural language queries to safe, parameterized SQL using Google's Gemini API and the LangChain framework. This project prioritizes security, schema validation, and comprehensive error handling.

[![Demo](https://img.shields.io/badge/Demo-Try%20it%20now-blue)](https://github.com/your-username/langchain-gemini-sql-agent#-quick-start)
[![Documentation](https://img.shields.io/badge/Documentation-Read%20the%20docs-blue)](https://langchain-sql-agent.readthedocs.io/)
[![Examples](https://img.shields.io/badge/Examples-See%20examples-green)](examples/)

## 🚀 Features

### Security First
- **SQL Injection Prevention**: Advanced pattern detection and parameterized query enforcement
- **Schema Validation**: All table and column references validated against database schema
- **Destructive Operation Confirmation**: Explicit user confirmation required for INSERT/UPDATE/DELETE operations
- **Automatic Safety Limits**: LIMIT clauses automatically added to SELECT queries
- **Comprehensive Audit Logging**: All operations logged for security monitoring

### AI-Powered
- **Google Gemini Integration**: Uses Gemini 1.5 Pro for natural language understanding
- **LangChain Framework**: Built on the robust LangChain agent framework
- **Structured Output**: Pydantic models ensure consistent, type-safe responses
- **Context-Aware**: Maintains conversation context for complex queries

### Enterprise Ready
- **Production-Grade Error Handling**: Graceful failure handling with detailed error messages
- **Comprehensive Testing**: Unit tests, integration tests, and security validation tests
- **Flexible Configuration**: Environment-based configuration with validation
- **Database Agnostic**: Supports SQLite, PostgreSQL, MySQL, and other SQLAlchemy-compatible databases

## 📋 Requirements

- Python 3.8+
- Google API Key for Gemini
- SQLAlchemy-compatible database

## 🛠️ Installation

### From Source

```bash
# Clone the repository
git clone https://github.com/langchain-sql-agent/gemini-sql-agent.git
cd gemini-sql-agent

# Install dependencies
pip install -r requirements.txt

# Install the package
pip install -e .
```

### Using pip (when published)

```bash
pip install langchain-gemini-sql-agent
```

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in your project root:

```env
# Required
GOOGLE_API_KEY=your_google_api_key_here
DATABASE_URI=sqlite:///sample.db

# Optional
MODEL_NAME=gemini-1.5-pro
TEMPERATURE=0.0
DEFAULT_LIMIT=100
LOG_LEVEL=INFO
REQUIRE_CONFIRMATION_FOR_DESTRUCTIVE=true
```

### Configuration File

You can also use a JSON configuration file:

```json
{
  "model_name": "gemini-1.5-pro",
  "temperature": 0.0,
  "default_limit": 100,
  "enable_logging": true,
  "require_confirmation_for_destructive": true,
  "db_schema": {
    "users": ["id", "name", "email", "created_at"],
    "orders": ["id", "user_id", "amount", "order_date"]
  }
}
```

## 🚀 Quick Start

### Basic Usage

```python
import os
from src.agent.gemini_sql_agent import GeminiSQLAgent

# Initialize the agent
agent = GeminiSQLAgent(
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    database_uri="sqlite:///sample.db",
    db_schema={
        "users": ["id", "name", "email", "created_at"],
        "orders": ["id", "user_id", "amount", "order_date"]
    }
)

# Process a query
response = agent.process_query("Show me all users created this week")

print(f"Generated SQL: {response.generated_sql}")
print(f"Safe: {response.is_safe}")
print(f"Results: {response.execution_result}")

# Clean up
agent.close()
```

### Context Manager Usage

```python
with GeminiSQLAgent(
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    database_uri="sqlite:///sample.db",
    db_schema=sample_schema
) as agent:
    response = agent.process_query("What's the total revenue by product category?")
    print(response.explanation)
```

### Destructive Operations

```python
# Destructive query requires confirmation
response = agent.process_query("Delete all cancelled orders")

if response.requires_confirmation:
    print("⚠️ Destructive operation detected!")
    print(f"SQL: {response.generated_sql}")
    
    # Confirm the operation
    confirmed_response = agent.process_query(
        "Delete all cancelled orders", 
        confirm_destructive=True
    )
    print(f"Executed: {confirmed_response.execution_result}")
```

## 📊 Example Queries

### Safe SELECT Queries
```python
queries = [
    "Show me all users",
    "What are the top 5 most expensive products?",
    "Find all orders from the last week",
    "Show me users who have placed more than 3 orders",
    "What's the total revenue by product category?",
    "Find the average order value",
    "Show me all pending orders",
    "What products are out of stock?"
]
```

### Complex Analytical Queries
```python
complex_queries = [
    "Show me the top 5 customers by total spending",
    "Find products that have never been ordered",
    "Show me the monthly sales trend for the last 6 months",
    "Find users who ordered more than 3 different products",
    "What's the average order value by product category?"
]
```

## 🔒 Security Features

### SQL Injection Prevention

The agent automatically detects and prevents common SQL injection patterns:

```python
# These queries will be rejected
injection_queries = [
    "SELECT * FROM users WHERE name = 'John' OR '1'='1'",
    "SELECT * FROM users; DROP TABLE users; --",
    "SELECT * FROM users UNION SELECT * FROM passwords"
]

for query in injection_queries:
    response = agent.process_query(query)
    print(f"Safe: {response.is_safe}")  # Will be False
    print(f"Errors: {response.validation_notes}")
```

### Schema Validation

All queries are validated against the provided database schema:

```python
# This will fail schema validation
response = agent.process_query("SELECT * FROM non_existent_table")
print(f"Safe: {response.is_safe}")  # Will be False
print(f"Validation Notes: {response.validation_notes}")
```

### Destructive Operation Confirmation

Destructive operations require explicit confirmation:

```python
# This requires confirmation
response = agent.process_query("DELETE FROM users WHERE id = 1")
print(f"Requires Confirmation: {response.requires_confirmation}")  # Will be True

# Confirm the operation
confirmed = agent.process_query(
    "DELETE FROM users WHERE id = 1", 
    confirm_destructive=True
)
```

## 🧪 Testing

### Run All Tests

```bash
pytest tests/ -v
```

### Run Specific Test Categories

```bash
# Unit tests
pytest tests/test_validators.py -v

# Agent tests
pytest tests/test_agent.py -v

# Integration tests
pytest tests/test_integration.py -v
```

### Run with Coverage

```bash
pytest tests/ --cov=src --cov-report=html
```

## 📁 Project Structure

```
gemini-sql-agent/
├── src/
│   ├── agent/
│   │   ├── gemini_sql_agent.py      # Main agent implementation
│   │   ├── validators.py            # SQL safety validators
│   │   └── tools.py                # Custom LangChain tools
│   ├── models/
│   │   ├── schemas.py              # Pydantic models
│   │   └── database.py             # Database connection handlers
│   └── utils/
│       ├── config.py               # Configuration management
│       └── logging_config.py       # Logging setup
├── examples/
│   ├── basic_usage.py              # Simple usage examples
│   ├── advanced_usage.py           # Complex scenarios
│   └── sample_database.py          # Sample database creation
├── tests/
│   ├── test_agent.py               # Agent unit tests
│   ├── test_validators.py          # Validator tests
│   └── test_integration.py         # Integration tests
├── config/
│   ├── config.json                 # Configuration template
│   └── env.example                 # Environment variables template
├── requirements.txt
├── setup.py
└── README.md
```

## 🔧 Advanced Configuration

### Custom Schema Definition

```python
custom_schema = {
    "users": ["id", "name", "email", "phone", "created_at"],
    "orders": ["id", "user_id", "product_id", "quantity", "total_amount", "order_date"],
    "products": ["id", "name", "description", "price", "category", "stock_quantity"],
    "categories": ["id", "name", "description", "parent_id"]
}

agent = GeminiSQLAgent(
    google_api_key=api_key,
    database_uri=database_uri,
    db_schema=custom_schema
)
```

### Custom Configuration

```python
from src.utils.config import Config

config = Config(
    google_api_key="your_key",
    database_uri="sqlite:///sample.db",
    model_name="gemini-1.5-pro",
    temperature=0.0,
    default_limit=50,
    require_confirmation_for_destructive=True,
    max_query_length=2000,
    allowed_query_types=["SELECT", "INSERT", "UPDATE", "DELETE"]
)

agent = GeminiSQLAgent(
    google_api_key=config.google_api_key,
    database_uri=config.database_uri,
    config=config
)
```

## 🚨 Error Handling

The agent provides comprehensive error handling:

```python
try:
    response = agent.process_query("Invalid query")
    
    if not response.is_safe:
        print(f"Query validation failed: {response.validation_notes}")
    
    if response.error_message:
        print(f"Execution error: {response.error_message}")
        
except Exception as e:
    print(f"Unexpected error: {e}")
```

## 📈 Performance Considerations

- **Connection Pooling**: Database connections are pooled for better performance
- **Query Caching**: Schema information is cached to reduce database calls
- **Async Support**: Built-in support for asynchronous operations
- **Rate Limiting**: Configurable rate limiting for API calls

## 🔍 Monitoring and Logging

### Security Logging

```python
from src.utils.logging_config import security_logger

# Security events are automatically logged
security_logger.log_sql_injection_attempt(query, user_input)
security_logger.log_destructive_operation(query, user)
security_logger.log_schema_violation(table, column, query)
```

### Custom Logging

```python
import logging
from src.utils.logging_config import setup_logging

# Setup custom logging
logger = setup_logging(
    log_level="DEBUG",
    log_file="logs/agent.log",
    enable_console=True
)
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Setup

```bash
# Clone and setup
git clone https://github.com/langchain-sql-agent/gemini-sql-agent.git
cd gemini-sql-agent

# Install development dependencies
pip install -e ".[dev]"

# Run tests
pytest tests/ -v

# Run linting
flake8 src/
black src/
mypy src/
```

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [LangChain](https://github.com/langchain-ai/langchain) for the amazing framework
- [Google Gemini](https://ai.google.dev/) for the powerful AI model
- [SQLAlchemy](https://www.sqlalchemy.org/) for database abstraction
- [Pydantic](https://pydantic.dev/) for data validation

## 📞 Support

- **Documentation**: [https://langchain-sql-agent.readthedocs.io/](https://langchain-sql-agent.readthedocs.io/)
- **Issues**: [GitHub Issues](https://github.com/your-username/langchain-gemini-sql-agent/issues)
- **Discussions**: [GitHub Discussions](https://github.com/your-username/langchain-gemini-sql-agent/discussions)
- **Security**: [Security Policy](SECURITY.md)
- **Contributing**: [Contributing Guidelines](CONTRIBUTING.md)

## 🔮 Roadmap

- [ ] Support for more database types (MongoDB, Redis, etc.)
- [ ] Advanced query optimization
- [ ] Real-time query monitoring dashboard
- [ ] Multi-language support
- [ ] GraphQL integration
- [ ] Advanced caching strategies

---

**⚠️ Security Notice**: This project prioritizes security and includes comprehensive SQL injection prevention. However, always validate and test your queries in a safe environment before using in production.
