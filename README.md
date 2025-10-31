# MultiToolsApi Agent

A versatile and extensible API agent built with FastAPI that provides multiple utility tools through a RESTful interface. This agent is designed to handle various operations including calculations, text processing, data transformation, validation, formatting, and data generation.

## Features

- 🚀 **FastAPI-based**: Modern, high-performance async API framework
- 🔧 **Multiple Built-in Tools**: Calculator, Text Processor, Data Transformer, Validator, Formatter, and Generator
- 🔌 **Extensible Architecture**: Easy to add custom tools
- 📝 **Comprehensive Logging**: Built-in logging for debugging and monitoring
- 🌐 **CORS Enabled**: Ready for frontend integration
- ⚡ **Async Support**: Background task execution capability
- 📊 **Health Monitoring**: Health check endpoints for monitoring

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup

1. Clone or navigate to the project directory:
```bash
cd /path/to/MultiTools
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the API

### Development Mode

Run the API server with auto-reload:

```bash
python main.py
```

The API will be available at `http://localhost:8000`

### Production Mode

For production, use uvicorn directly:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

## API Documentation

Once the server is running, you can access:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`
- **OpenAPI JSON**: `http://localhost:8000/openapi.json`

## Available Endpoints

### Health Check

- `GET /` - Root endpoint (health check)
- `GET /health` - Health check endpoint

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-01T12:00:00",
  "version": "1.0.0"
}
```

### Tools Management

- `GET /tools` - List all available tools
- `GET /tools/{tool_name}/info` - Get information about a specific tool
- `POST /tools/register` - Register a new tool (coming soon)
- `POST /tools/execute` - Execute a tool with parameters

## Available Tools

### 1. Calculator Tool (`calculator`)

Perform mathematical operations on numbers.

**Parameters:**
```json
{
  "operation": "add|subtract|multiply|divide|power",
  "operands": [1, 2, 3]
}
```

**Example Request:**
```bash
curl -X POST "http://localhost:8000/tools/execute" \
  -H "Content-Type: application/json" \
  -d '{
    "tool_name": "calculator",
    "parameters": {
      "operation": "add",
      "operands": [10, 20, 30]
    }
  }'
```

**Example Response:**
```json
{
  "success": true,
  "result": {
    "result": 60,
    "operation": "add",
    "operands": [10, 20, 30]
  },
  "message": "Tool 'calculator' executed successfully",
  "execution_time": 0.0012,
  "timestamp": "2024-01-01T12:00:00"
}
```

### 2. Text Processor Tool (`text_processor`)

Process text with various operations.

**Parameters:**
```json
{
  "text": "Hello World",
  "operations": ["uppercase", "lowercase", "reverse", "count_words", "remove_whitespace", "title_case"]
}
```

**Example Request:**
```bash
curl -X POST "http://localhost:8000/tools/execute" \
  -H "Content-Type: application/json" \
  -d '{
    "tool_name": "text_processor",
    "parameters": {
      "text": "Hello World from MultiTools",
      "operations": ["uppercase", "count_words"]
    }
  }'
```

### 3. Data Transformer Tool (`data_transformer`)

Transform data structures between different formats.

**Parameters:**
```json
{
  "data": {...},
  "transform_type": "json|stringify|flatten|nested"
}
```

**Example Request:**
```bash
curl -X POST "http://localhost:8000/tools/execute" \
  -H "Content-Type: application/json" \
  -d '{
    "tool_name": "data_transformer",
    "parameters": {
      "data": {"user": {"name": "John", "age": 30}},
      "transform_type": "flatten"
    }
  }'
```

### 4. Validator Tool (`validator`)

Validate data based on custom rules.

**Parameters:**
```json
{
  "data": "value to validate",
  "rules": {
    "type": "string",
    "length": {"min": 5, "max": 20},
    "range": {"min": 0, "max": 100}
  }
}
```

**Example Request:**
```bash
curl -X POST "http://localhost:8000/tools/execute" \
  -H "Content-Type: application/json" \
  -d '{
    "tool_name": "validator",
    "parameters": {
      "data": "Hello",
      "rules": {
        "type": "string",
        "length": {"min": 3, "max": 10}
      }
    }
  }'
```

### 5. Formatter Tool (`formatter`)

Format data in various output formats.

**Parameters:**
```json
{
  "data": {...},
  "format_type": "json|compact_json|csv|yaml_like"
}
```

**Example Request:**
```bash
curl -X POST "http://localhost:8000/tools/execute" \
  -H "Content-Type: application/json" \
  -d '{
    "tool_name": "formatter",
    "parameters": {
      "data": {"name": "John", "age": 30},
      "format_type": "json"
    }
  }'
```

### 6. Generator Tool (`generator`)

Generate data based on patterns.

**Parameters:**
```json
{
  "generator_type": "sequence|random_string|uuid|timestamp",
  "config": {
    "start": 0,
    "end": 10,
    "step": 1,
    "length": 10,
    "format": "iso"
  }
}
```

**Example Request:**
```bash
curl -X POST "http://localhost:8000/tools/execute" \
  -H "Content-Type: application/json" \
  -d '{
    "tool_name": "generator",
    "parameters": {
      "generator_type": "uuid"
    }
  }'
```

## Usage Examples

### Python Example

```python
import requests

# Execute calculator tool
response = requests.post(
    "http://localhost:8000/tools/execute",
    json={
        "tool_name": "calculator",
        "parameters": {
            "operation": "multiply",
            "operands": [5, 6, 2]
        }
    }
)
print(response.json())

# List all available tools
response = requests.get("http://localhost:8000/tools")
print(response.json())
```

### JavaScript/TypeScript Example

```javascript
// Execute text processor tool
const response = await fetch('http://localhost:8000/tools/execute', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    tool_name: 'text_processor',
    parameters: {
      text: 'Hello World',
      operations: ['uppercase', 'reverse']
    }
  })
});

const result = await response.json();
console.log(result);
```

### cURL Example

```bash
# Health check
curl http://localhost:8000/health

# List tools
curl http://localhost:8000/tools

# Execute tool
curl -X POST "http://localhost:8000/tools/execute" \
  -H "Content-Type: application/json" \
  -d '{
    "tool_name": "calculator",
    "parameters": {
      "operation": "add",
      "operands": [1, 2, 3, 4, 5]
    }
  }'
```

## Extending the Agent

### Adding Custom Tools

You can extend the agent by adding custom tools to the `ToolRegistry` class:

```python
# In main.py, after initialization
def my_custom_tool(params: Dict[str, Any]) -> Dict[str, Any]:
    """Your custom tool description"""
    # Your tool logic here
    return {"result": "custom output"}

tool_registry.register_tool("my_custom_tool", my_custom_tool)
```

## Project Structure

```
MultiTools/
├── main.py              # Main API application
├── requirements.txt     # Python dependencies
├── README.md           # This file
└── examples/           # Example scripts (optional)
```

## Error Handling

The API returns appropriate HTTP status codes:

- `200 OK`: Successful execution
- `400 Bad Request`: Invalid parameters or tool-specific errors
- `404 Not Found`: Tool not found
- `500 Internal Server Error`: Unexpected server errors

All error responses include a descriptive message:

```json
{
  "detail": "Tool 'unknown_tool' not found. Available tools: ['calculator', ...]"
}
```

## Testing

Test the API using the interactive documentation at `/docs` or use the provided examples above.

### Quick Test

```bash
# Start the server
python main.py

# In another terminal, test health endpoint
curl http://localhost:8000/health

# List available tools
curl http://localhost:8000/tools

# Execute a calculator operation
curl -X POST "http://localhost:8000/tools/execute" \
  -H "Content-Type: application/json" \
  -d '{"tool_name": "calculator", "parameters": {"operation": "add", "operands": [10, 20]}}'
```

## Security Considerations

For production deployment, consider:

1. **Authentication**: Add API key or JWT authentication
2. **Rate Limiting**: Implement rate limiting to prevent abuse
3. **CORS**: Restrict CORS origins to specific domains
4. **Input Validation**: Enhanced input validation for sensitive operations
5. **HTTPS**: Use HTTPS in production
6. **Environment Variables**: Store sensitive configuration in environment variables

## Performance

- FastAPI provides excellent performance with async support
- Tools are executed synchronously but the API supports async operations
- Execution time is tracked and returned in responses

## Contributing

To add new tools or improve existing ones:

1. Follow the existing tool pattern
2. Add proper error handling
3. Include docstrings
4. Update this README with tool documentation

## License

This project is open source and available for use.

## Support

For issues or questions, please refer to the API documentation at `/docs` when the server is running.

---

**Version**: 1.0.0  
**Last Updated**: 2024

