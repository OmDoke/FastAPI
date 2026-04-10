import logging
from fastapi import FastAPI, HTTPException
from models.request_model import GenerateRequest
from models.response_model import GenerateResponse
from services.llm_service import generate_insights

# Configure Logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="LLM Insights API",
    description="A FastAPI service integrating with Google Gemini API to return structured JSON insights.",
    version="1.0.0"
)

@app.post(
    "/generate", 
    response_model=GenerateResponse,
    summary="Generate Insights",
    description="Analyzes the input prompt and returns structured JSON containing summary, keywords, sentiment, use cases, and difficulty."
)
async def generate_endpoint(request: GenerateRequest):
    logger.info(f"Received request with prompt length: {len(request.prompt)}")
    
    try:
        # Call the LLM service asynchronously
        result = await generate_insights(request.prompt)
        
        # Pydantic will automatically validate the returned dict
        # against the GenerateResponse response_model
        return result
        
    except ValueError as ve:
        logger.error(f"Configuration error: {ve}")
        raise HTTPException(status_code=500, detail=str(ve))
    except RuntimeError as re:
        logger.error(f"Runtime execution error: {re}")
        raise HTTPException(status_code=502, detail="Failed to get a valid response from the backend AI service.")
    except Exception as e:
        logger.exception("Unexpected error occurred in /generate endpoint.")
        raise HTTPException(status_code=500, detail="An internal server error occurred.")

@app.get("/health", summary="Health Check")
async def health_check():
    """
    Simple health check endpoint to confirm the server is running.
    """
    return {"status": "healthy"}
