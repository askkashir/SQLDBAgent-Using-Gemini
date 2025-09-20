"""
Demo script for the LangChain Gemini SQL Agent.
"""

import os
import sys
from pathlib import Path

# Add the src directory to the Python path
sys.path.insert(0, str(Path(__file__).parent / "src"))

def create_demo_database():
    """Create a demo database for testing."""
    from examples.sample_database import create_sample_database
    create_sample_database("demo.db")
    print("✅ Demo database created: demo.db")

def run_demo():
    """Run the demo."""
    print("🚀 LangChain Gemini SQL Agent Demo")
    print("=" * 50)
    
    # Check for API key
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("❌ GOOGLE_API_KEY environment variable not set")
        print("Please set it with: export GOOGLE_API_KEY='your_api_key_here'")
        return False
    
    try:
        from src.agent.gemini_sql_agent import GeminiSQLAgent
        
        # Create demo database
        create_demo_database()
        
        # Sample schema
        schema = {
            "users": ["id", "name", "email", "phone", "created_at", "updated_at"],
            "orders": ["id", "user_id", "product_id", "quantity", "total_amount", "order_date", "status"],
            "products": ["id", "name", "description", "price", "category", "stock_quantity", "created_at"]
        }
        
        print("\n🔧 Initializing Gemini SQL Agent...")
        
        # Initialize agent
        with GeminiSQLAgent(
            google_api_key=api_key,
            database_uri="sqlite:///demo.db",
            db_schema=schema
        ) as agent:
            
            print("✅ Agent initialized successfully!")
            
            # Demo queries
            demo_queries = [
                "Show me all users",
                "What are the top 3 most expensive products?",
                "How many orders are there?",
                "Show me users who have placed orders"
            ]
            
            print("\n📝 Running demo queries...")
            print("-" * 50)
            
            for i, query in enumerate(demo_queries, 1):
                print(f"\n{i}. Query: {query}")
                print("-" * 30)
                
                try:
                    response = agent.process_query(query)
                    
                    print(f"Generated SQL: {response.generated_sql}")
                    print(f"Query Type: {response.query_type}")
                    print(f"Safe: {response.is_safe}")
                    print(f"Execution Time: {response.execution_time_ms:.2f}ms")
                    
                    if response.execution_result and response.execution_result.get("success"):
                        data = response.execution_result.get("data", [])
                        row_count = response.execution_result.get("row_count", 0)
                        print(f"Results: {row_count} rows returned")
                        
                        if data:
                            print("Sample data:")
                            for j, row in enumerate(data[:3]):  # Show first 3 rows
                                print(f"  {j+1}. {row}")
                            if len(data) > 3:
                                print(f"  ... and {len(data) - 3} more rows")
                    else:
                        print(f"Error: {response.error_message or 'Query not executed'}")
                    
                    print(f"Explanation: {response.explanation}")
                    
                except Exception as e:
                    print(f"❌ Error processing query: {e}")
            
            # Test schema info
            print("\n📊 Database Schema Information")
            print("-" * 50)
            schema_info = agent.get_schema_info()
            for table, columns in schema_info.items():
                print(f"Table: {table}")
                print(f"  Columns: {', '.join(columns)}")
            
            # Test connection
            print(f"\n🔗 Database connection status: {agent.validate_connection()}")
        
        print("\n✅ Demo completed successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Demo failed: {e}")
        return False
    
    finally:
        # Cleanup demo database
        if os.path.exists("demo.db"):
            os.remove("demo.db")
            print("🧹 Demo database cleaned up")

def main():
    """Main demo function."""
    success = run_demo()
    
    if success:
        print("\n🎉 Demo completed successfully!")
        print("\nNext steps:")
        print("1. Check out the examples/ directory for more usage examples")
        print("2. Read the README.md for detailed documentation")
        print("3. Run 'python test_installation.py' to verify your installation")
    else:
        print("\n❌ Demo failed. Please check the errors above.")
    
    return success

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
