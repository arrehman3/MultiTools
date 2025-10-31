"""
Example usage scripts for MultiToolsApi Agent
"""
import requests
import json

BASE_URL = "http://localhost:8000"

def print_response(response, title=""):
    """Pretty print API response"""
    if title:
        print(f"\n{'='*60}")
        print(f"{title}")
        print(f"{'='*60}")
    print(json.dumps(response, indent=2))

def test_health_check():
    """Test health check endpoint"""
    response = requests.get(f"{BASE_URL}/health")
    print_response(response.json(), "Health Check")

def test_list_tools():
    """List all available tools"""
    response = requests.get(f"{BASE_URL}/tools")
    print_response(response.json(), "Available Tools")

def test_calculator():
    """Test calculator tool"""
    print("\n" + "="*60)
    print("Calculator Tool Examples")
    print("="*60)
    
    # Addition
    response = requests.post(
        f"{BASE_URL}/tools/execute",
        json={
            "tool_name": "calculator",
            "parameters": {
                "operation": "add",
                "operands": [10, 20, 30, 40]
            }
        }
    )
    print_response(response.json(), "Addition")
    
    # Multiplication
    response = requests.post(
        f"{BASE_URL}/tools/execute",
        json={
            "tool_name": "calculator",
            "parameters": {
                "operation": "multiply",
                "operands": [5, 6, 2]
            }
        }
    )
    print_response(response.json(), "Multiplication")
    
    # Division
    response = requests.post(
        f"{BASE_URL}/tools/execute",
        json={
            "tool_name": "calculator",
            "parameters": {
                "operation": "divide",
                "operands": [100, 5, 2]
            }
        }
    )
    print_response(response.json(), "Division")

def test_text_processor():
    """Test text processor tool"""
    print("\n" + "="*60)
    print("Text Processor Tool Examples")
    print("="*60)
    
    response = requests.post(
        f"{BASE_URL}/tools/execute",
        json={
            "tool_name": "text_processor",
            "parameters": {
                "text": "Hello World from MultiTools",
                "operations": ["uppercase", "count_words"]
            }
        }
    )
    print_response(response.json(), "Text Processing")

def test_data_transformer():
    """Test data transformer tool"""
    print("\n" + "="*60)
    print("Data Transformer Tool Examples")
    print("="*60)
    
    # Flatten nested dictionary
    response = requests.post(
        f"{BASE_URL}/tools/execute",
        json={
            "tool_name": "data_transformer",
            "parameters": {
                "data": {
                    "user": {
                        "name": "John",
                        "age": 30,
                        "address": {
                            "city": "New York",
                            "zip": "10001"
                        }
                    }
                },
                "transform_type": "flatten"
            }
        }
    )
    print_response(response.json(), "Flatten Nested Dictionary")

def test_validator():
    """Test validator tool"""
    print("\n" + "="*60)
    print("Validator Tool Examples")
    print("="*60)
    
    response = requests.post(
        f"{BASE_URL}/tools/execute",
        json={
            "tool_name": "validator",
            "parameters": {
                "data": "Hello World",
                "rules": {
                    "type": "string",
                    "length": {"min": 5, "max": 20}
                }
            }
        }
    )
    print_response(response.json(), "Validation")

def test_formatter():
    """Test formatter tool"""
    print("\n" + "="*60)
    print("Formatter Tool Examples")
    print("="*60)
    
    response = requests.post(
        f"{BASE_URL}/tools/execute",
        json={
            "tool_name": "formatter",
            "parameters": {
                "data": {
                    "name": "John Doe",
                    "age": 30,
                    "email": "john@example.com"
                },
                "format_type": "json"
            }
        }
    )
    print_response(response.json(), "JSON Formatting")

def test_generator():
    """Test generator tool"""
    print("\n" + "="*60)
    print("Generator Tool Examples")
    print("="*60)
    
    # Generate UUID
    response = requests.post(
        f"{BASE_URL}/tools/execute",
        json={
            "tool_name": "generator",
            "parameters": {
                "generator_type": "uuid"
            }
        }
    )
    print_response(response.json(), "UUID Generation")
    
    # Generate sequence
    response = requests.post(
        f"{BASE_URL}/tools/execute",
        json={
            "tool_name": "generator",
            "parameters": {
                "generator_type": "sequence",
                "config": {
                    "start": 0,
                    "end": 20,
                    "step": 2
                }
            }
        }
    )
    print_response(response.json(), "Sequence Generation")
    
    # Generate timestamp
    response = requests.post(
        f"{BASE_URL}/tools/execute",
        json={
            "tool_name": "generator",
            "parameters": {
                "generator_type": "timestamp",
                "config": {
                    "format": "iso"
                }
            }
        }
    )
    print_response(response.json(), "Timestamp Generation")

def test_tool_info():
    """Test getting tool information"""
    response = requests.get(f"{BASE_URL}/tools/calculator/info")
    print_response(response.json(), "Calculator Tool Info")

def main():
    """Run all example tests"""
    print("\n" + "="*60)
    print("MultiToolsApi Agent - Example Usage")
    print("="*60)
    print("\nMake sure the API server is running on http://localhost:8000")
    print("Start the server with: python main.py\n")
    
    try:
        # Basic endpoints
        test_health_check()
        test_list_tools()
        
        # Tool examples
        test_calculator()
        test_text_processor()
        test_data_transformer()
        test_validator()
        test_formatter()
        test_generator()
        
        # Tool info
        test_tool_info()
        
        print("\n" + "="*60)
        print("All tests completed successfully!")
        print("="*60 + "\n")
        
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Could not connect to the API server.")
        print("   Please make sure the server is running on http://localhost:8000")
        print("   Start the server with: python main.py\n")
    except Exception as e:
        print(f"\n❌ Error: {str(e)}\n")

if __name__ == "__main__":
    main()

