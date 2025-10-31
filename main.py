"""
MultiToolsApi Agent - A versatile API agent that handles multiple tool operations
"""
from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
import uvicorn
import logging
from datetime import datetime
import json

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="MultiToolsApi Agent",
    description="A versatile API agent for handling multiple tool operations",
    version="1.0.0"
)

# CORS middleware for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request/Response Models
class ToolRequest(BaseModel):
    tool_name: str
    parameters: Dict[str, Any]
    async_execution: Optional[bool] = False

class ToolResponse(BaseModel):
    success: bool
    result: Any
    message: str
    execution_time: Optional[float] = None
    timestamp: str

class HealthResponse(BaseModel):
    status: str
    timestamp: str
    version: str

# Tool Registry
class ToolRegistry:
    """Registry for managing available tools"""
    
    def __init__(self):
        self.tools = {}
        self.register_default_tools()
    
    def register_default_tools(self):
        """Register default tools"""
        self.tools = {
            "calculator": self.calculator_tool,
            "text_processor": self.text_processor_tool,
            "data_transformer": self.data_transformer_tool,
            "validator": self.validator_tool,
            "formatter": self.formatter_tool,
            "generator": self.generator_tool,
        }
    
    def register_tool(self, name: str, tool_func):
        """Register a new tool"""
        self.tools[name] = tool_func
        logger.info(f"Registered tool: {name}")
    
    def get_tool(self, name: str):
        """Get a tool by name"""
        return self.tools.get(name)
    
    def list_tools(self) -> List[str]:
        """List all available tools"""
        return list(self.tools.keys())
    
    # Tool Implementations
    def calculator_tool(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Perform mathematical calculations"""
        operation = params.get("operation")
        operands = params.get("operands", [])
        
        if not operation or not operands:
            raise ValueError("Operation and operands are required")
        
        try:
            if operation == "add":
                result = sum(float(x) for x in operands)
            elif operation == "subtract":
                result = float(operands[0]) - sum(float(x) for x in operands[1:])
            elif operation == "multiply":
                result = 1
                for x in operands:
                    result *= float(x)
            elif operation == "divide":
                result = float(operands[0])
                for x in operands[1:]:
                    result /= float(x)
            elif operation == "power":
                result = float(operands[0]) ** float(operands[1]) if len(operands) >= 2 else float(operands[0])
            else:
                raise ValueError(f"Unknown operation: {operation}")
            
            return {"result": result, "operation": operation, "operands": operands}
        except Exception as e:
            raise ValueError(f"Calculation error: {str(e)}")
    
    def text_processor_tool(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Process text with various operations"""
        text = params.get("text", "")
        operations = params.get("operations", [])
        
        if not text:
            raise ValueError("Text is required")
        
        result = text
        applied_ops = []
        
        for op in operations:
            if op == "uppercase":
                result = result.upper()
                applied_ops.append("uppercase")
            elif op == "lowercase":
                result = result.lower()
                applied_ops.append("lowercase")
            elif op == "reverse":
                result = result[::-1]
                applied_ops.append("reverse")
            elif op == "count_words":
                word_count = len(result.split())
                applied_ops.append(f"count_words: {word_count}")
            elif op == "remove_whitespace":
                result = " ".join(result.split())
                applied_ops.append("remove_whitespace")
            elif op == "title_case":
                result = result.title()
                applied_ops.append("title_case")
        
        return {
            "original": text,
            "processed": result,
            "operations_applied": applied_ops
        }
    
    def data_transformer_tool(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Transform data structures"""
        data = params.get("data")
        transform_type = params.get("transform_type", "json")
        
        if data is None:
            raise ValueError("Data is required")
        
        try:
            if transform_type == "json":
                if isinstance(data, str):
                    result = json.loads(data)
                else:
                    result = json.loads(json.dumps(data))
            elif transform_type == "stringify":
                result = json.dumps(data)
            elif transform_type == "flatten":
                result = self._flatten_dict(data)
            elif transform_type == "nested":
                result = self._nest_dict(data)
            else:
                raise ValueError(f"Unknown transform type: {transform_type}")
            
            return {"transformed_data": result, "transform_type": transform_type}
        except Exception as e:
            raise ValueError(f"Transformation error: {str(e)}")
    
    def _flatten_dict(self, d: Dict, parent_key: str = '', sep: str = '.') -> Dict:
        """Flatten nested dictionary"""
        items = []
        for k, v in d.items():
            new_key = f"{parent_key}{sep}{k}" if parent_key else k
            if isinstance(v, dict):
                items.extend(self._flatten_dict(v, new_key, sep=sep).items())
            else:
                items.append((new_key, v))
        return dict(items)
    
    def _nest_dict(self, d: Dict, sep: str = '.') -> Dict:
        """Create nested dictionary from flattened dict"""
        result = {}
        for k, v in d.items():
            keys = k.split(sep)
            current = result
            for key in keys[:-1]:
                current = current.setdefault(key, {})
            current[keys[-1]] = v
        return result
    
    def validator_tool(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Validate data based on rules"""
        data = params.get("data")
        validation_rules = params.get("rules", {})
        
        if data is None:
            raise ValueError("Data is required")
        
        validation_results = {}
        is_valid = True
        
        # Type validation
        if "type" in validation_rules:
            expected_type = validation_rules["type"]
            actual_type = type(data).__name__
            validation_results["type"] = {
                "expected": expected_type,
                "actual": actual_type,
                "valid": expected_type.lower() == actual_type.lower()
            }
            if not validation_results["type"]["valid"]:
                is_valid = False
        
        # Range validation for numbers
        if isinstance(data, (int, float)) and "range" in validation_rules:
            min_val = validation_rules["range"].get("min")
            max_val = validation_rules["range"].get("max")
            if min_val is not None and data < min_val:
                is_valid = False
            if max_val is not None and data > max_val:
                is_valid = False
            validation_results["range"] = {"valid": is_valid}
        
        # String length validation
        if isinstance(data, str) and "length" in validation_rules:
            min_len = validation_rules["length"].get("min")
            max_len = validation_rules["length"].get("max")
            actual_len = len(data)
            validation_results["length"] = {
                "actual": actual_len,
                "min": min_len,
                "max": max_len,
                "valid": (min_len is None or actual_len >= min_len) and 
                        (max_len is None or actual_len <= max_len)
            }
            if not validation_results["length"]["valid"]:
                is_valid = False
        
        return {
            "is_valid": is_valid,
            "data": data,
            "validation_results": validation_results
        }
    
    def formatter_tool(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Format data in various formats"""
        data = params.get("data")
        format_type = params.get("format_type", "json")
        
        if data is None:
            raise ValueError("Data is required")
        
        try:
            if format_type == "json":
                result = json.dumps(data, indent=2)
            elif format_type == "compact_json":
                result = json.dumps(data, separators=(',', ':'))
            elif format_type == "csv":
                if isinstance(data, list) and len(data) > 0:
                    if isinstance(data[0], dict):
                        headers = list(data[0].keys())
                        rows = [",".join(str(item.get(h, "")) for h in headers) for item in data]
                        result = ",".join(headers) + "\n" + "\n".join(rows)
                    else:
                        result = ",".join(str(x) for x in data)
                else:
                    result = str(data)
            elif format_type == "yaml_like":
                result = self._to_yaml_like(data)
            else:
                raise ValueError(f"Unknown format type: {format_type}")
            
            return {"formatted_data": result, "format_type": format_type}
        except Exception as e:
            raise ValueError(f"Formatting error: {str(e)}")
    
    def _to_yaml_like(self, data: Any, indent: int = 0) -> str:
        """Convert data to YAML-like format"""
        spaces = "  " * indent
        if isinstance(data, dict):
            lines = []
            for k, v in data.items():
                if isinstance(v, (dict, list)):
                    lines.append(f"{spaces}{k}:")
                    lines.append(self._to_yaml_like(v, indent + 1))
                else:
                    lines.append(f"{spaces}{k}: {v}")
            return "\n".join(lines)
        elif isinstance(data, list):
            lines = []
            for item in data:
                if isinstance(item, (dict, list)):
                    lines.append(f"{spaces}-")
                    lines.append(self._to_yaml_like(item, indent + 1))
                else:
                    lines.append(f"{spaces}- {item}")
            return "\n".join(lines)
        else:
            return f"{spaces}{data}"
    
    def generator_tool(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Generate data based on patterns"""
        generator_type = params.get("generator_type")
        config = params.get("config", {})
        
        if not generator_type:
            raise ValueError("Generator type is required")
        
        try:
            if generator_type == "sequence":
                start = config.get("start", 0)
                end = config.get("end", 10)
                step = config.get("step", 1)
                result = list(range(start, end, step))
            elif generator_type == "random_string":
                import random
                import string
                length = config.get("length", 10)
                charset = config.get("charset", string.ascii_letters + string.digits)
                result = ''.join(random.choice(charset) for _ in range(length))
            elif generator_type == "uuid":
                import uuid
                result = str(uuid.uuid4())
            elif generator_type == "timestamp":
                format_type = config.get("format", "iso")
                if format_type == "iso":
                    result = datetime.now().isoformat()
                elif format_type == "unix":
                    result = datetime.now().timestamp()
                else:
                    result = datetime.now().strftime(format_type)
            else:
                raise ValueError(f"Unknown generator type: {generator_type}")
            
            return {"generated": result, "generator_type": generator_type}
        except Exception as e:
            raise ValueError(f"Generation error: {str(e)}")

# Initialize tool registry
tool_registry = ToolRegistry()

# Background task storage (for async execution tracking)
background_tasks_status = {}

@app.get("/", response_model=HealthResponse)
async def root():
    """Root endpoint - health check"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0"
    }

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0"
    }

@app.get("/tools")
async def list_tools():
    """List all available tools"""
    return {
        "tools": tool_registry.list_tools(),
        "count": len(tool_registry.list_tools())
    }

@app.post("/tools/register")
async def register_tool(tool_name: str, tool_description: str):
    """Register a new tool (placeholder for dynamic registration)"""
    return {
        "message": "Tool registration endpoint",
        "note": "Custom tool registration coming soon"
    }

@app.post("/tools/execute", response_model=ToolResponse)
async def execute_tool(request: ToolRequest, background_tasks: BackgroundTasks):
    """Execute a tool with given parameters"""
    start_time = datetime.now()
    
    try:
        tool = tool_registry.get_tool(request.tool_name)
        if not tool:
            raise HTTPException(
                status_code=404,
                detail=f"Tool '{request.tool_name}' not found. Available tools: {tool_registry.list_tools()}"
            )
        
        # Execute tool
        result = tool(request.parameters)
        
        # Calculate execution time
        execution_time = (datetime.now() - start_time).total_seconds()
        
        logger.info(f"Tool '{request.tool_name}' executed successfully in {execution_time:.4f}s")
        
        return ToolResponse(
            success=True,
            result=result,
            message=f"Tool '{request.tool_name}' executed successfully",
            execution_time=execution_time,
            timestamp=datetime.now().isoformat()
        )
    
    except ValueError as e:
        execution_time = (datetime.now() - start_time).total_seconds()
        logger.error(f"Tool execution error: {str(e)}")
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
    except Exception as e:
        execution_time = (datetime.now() - start_time).total_seconds()
        logger.error(f"Unexpected error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Internal server error: {str(e)}"
        )

@app.get("/tools/{tool_name}/info")
async def get_tool_info(tool_name: str):
    """Get information about a specific tool"""
    tool = tool_registry.get_tool(tool_name)
    if not tool:
        raise HTTPException(
            status_code=404,
            detail=f"Tool '{tool_name}' not found"
        )
    
    return {
        "tool_name": tool_name,
        "available": True,
        "description": tool.__doc__ or "No description available"
    }

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )

