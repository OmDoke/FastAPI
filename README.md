# FastAPI
A lightweight and production-ready REST API built using FastAPI that integrates with LLM providers like OpenAI or Google to generate structured JSON responses from user prompts. 

## Features
- **LLM Integration**: Supports OpenAI and Google Gemini out of the box
- **Structured Output**: Enforces JSON schema for consistent responses
- **Streaming Support**: Real-time response streaming for better UX
- **Async Processing**: Non-blocking I/O for high performance
- **Environment Config**: Easy API key management via `.env`
- **Health Monitoring**: Built-in `/health` endpoint

## Prerequisites
- Python 3.8+
- pip (Python package installer)

## Installation

1. **Clone the repository** (if applicable)
   ```bash
   git clone <repository-url>
   cd FastAPI
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   Create a `.env` file in the project root with the following:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   GOOGLE_API_KEY=your_google_api_key_here
   ```

## Usage

### Run the server
```bash
uvicorn main:app --reload
```

The server will start at `http://localhost:8000`.

### API Endpoints

#### Health Check
```http
GET /health
```

**Response:**
```json
{
  "status": "ok",
  "model": "openai",
  "version": "1.0.0"
}
```

#### Generate Structured Response
```http
POST /generate
```

**Request Body:**
```json
{
  "prompt": "What is the capital of France?",
  "model": "openai",
  "response_format": {
    "type": "json_schema",
    "schema": {
      "type": "object",
      "properties": {
        "capital": {
          "type": "string",
          "description": "The capital city"
        },
        "country": {
          "type": "string",
          "description": "The country name"
        }
      },
      "required": ["capital", "country"]
    }
  }
}
```

**Response (Success):**
```json
{
  "status": "success",
  "model": "openai",
  "response": {
    "capital": "Paris",
    "country": "France"
  }
}
```

**Response (Error):**
```json
{
  "status": "error",
  "message": "Invalid response format",
  "details": "..."
}
```

### Streaming Response

Use the `stream=true` query parameter to enable streaming:
```http
POST /generate?stream=true
```

**Response (Streaming):**
```
data: {"status": "streaming", "model": "openai", "token": "{"}
data: {"status": "streaming", "model": "openai", "token": "\"c"}
data: {"status": "streaming", "model": "openai", "token": "ap"}
...
data: {"status": "complete", "model": "openai", "response": {...}}
```

## Configuration

### Model Selection
Use the `model` query parameter to switch between providers:
- `?model=openai` - Use OpenAI (default)
- `?model=google` - Use Google Gemini

### Response Format
Define the desired output structure using `response_format`. The API will validate and transform the LLM response to match the schema.

### Streaming
Enable streaming with `?stream=true` for real-time token delivery.

## Development

### Testing
Run the built-in tests:
```bash
python -m pytest tests/
```

### Adding New LLM Providers

1. Create a new provider class in `providers/` that implements the `LLMProvider` interface
2. Add the provider to the `get_provider` function in `providers/factory.py`
3. Update `main.py` to register the new model
4. Add environment variables for API keys

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
