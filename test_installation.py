"""
Test script to verify the installation and basic functionality.
"""

import sys
import os
from pathlib import Path

# Add the src directory to the Python path
sys.path.insert(0, str(Path(__file__).parent / "src"))

def test_imports():
    """Test that all modules can be imported."""
    try:
        from src.agent.gemini_sql_agent import GeminiSQLAgent
        from src.agent.validators import SafeSQLValidator
        from src.agent.tools import SafeSQLQueryTool
        from src.models.schemas import SQLQueryRequest, SQLQueryResponse, DatabaseSchema
        from src.models.database import DatabaseManager
        from src.utils.config import Config
        from src.utils.logging_config import setup_logging
        print("✅ All imports successful")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_configuration():
    """Test configuration loading."""
    try:
        from src.utils.config import Config
        config = Config(
            google_api_key="test_key",
            database_uri="sqlite:///:memory:",
            model_name="gemini-1.5-pro",
            temperature=0.0
        )
        print("✅ Configuration creation successful")
        return True
    except Exception as e:
        print(f"❌ Configuration error: {e}")
        return False

def test_validator():
    """Test SQL validator."""
    try:
        from src.agent.validators import SafeSQLValidator
        
        schema = {
            "users": ["id", "name", "email"],
            "orders": ["id", "user_id", "amount"]
        }
        
        validator = SafeSQLValidator(schema)
        
        # Test valid query
        result = validator.validate_sql("SELECT * FROM users WHERE id = 1")
        if result.is_valid:
            print("✅ SQL validator working correctly")
            return True
        else:
            print(f"❌ SQL validator failed: {result.errors}")
            return False
    except Exception as e:
        print(f"❌ Validator error: {e}")
        return False

def test_database_manager():
    """Test database manager."""
    try:
        from src.models.database import DatabaseManager
        
        db_manager = DatabaseManager("sqlite:///:memory:")
        db_manager.connect()
        
        # Test connection
        if db_manager.validate_connection():
            print("✅ Database manager working correctly")
            db_manager.disconnect()
            return True
        else:
            print("❌ Database connection failed")
            return False
    except Exception as e:
        print(f"❌ Database manager error: {e}")
        return False

def test_schema_models():
    """Test Pydantic models."""
    try:
        from src.models.schemas import SQLQueryRequest, SQLQueryResponse, DatabaseSchema
        
        # Test request model
        request = SQLQueryRequest(
            natural_language_query="Show me all users",
            confirm_destructive=False
        )
        
        # Test response model
        response = SQLQueryResponse(
            original_query="Show me all users",
            generated_sql="SELECT * FROM users",
            query_type="SELECT",
            is_safe=True,
            explanation="This query retrieves all users from the database"
        )
        
        # Test schema model
        schema = DatabaseSchema(
            tables={
                "users": ["id", "name", "email"],
                "orders": ["id", "user_id", "amount"]
            }
        )
        
        print("✅ Pydantic models working correctly")
        return True
    except Exception as e:
        print(f"❌ Schema models error: {e}")
        return False

def main():
    """Run all tests."""
    print("🧪 Testing LangChain Gemini SQL Agent Installation")
    print("=" * 60)
    
    tests = [
        ("Import Tests", test_imports),
        ("Configuration Tests", test_configuration),
        ("Validator Tests", test_validator),
        ("Database Manager Tests", test_database_manager),
        ("Schema Models Tests", test_schema_models)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n🔍 Running {test_name}...")
        if test_func():
            passed += 1
        else:
            print(f"❌ {test_name} failed")
    
    print("\n" + "=" * 60)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Installation is working correctly.")
        return True
    else:
        print("⚠️ Some tests failed. Please check the errors above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
