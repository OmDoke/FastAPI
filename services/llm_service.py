import json
import logging
from google import genai
from google.genai import types
from config import settings
from typing import Dict, Any
from tenacity import retry, wait_exponential, stop_after_attempt, retry_if_exception, stop_after_delay

logger = logging.getLogger(__name__)

# Basic initial configuration warning
if not settings.GEMINI_API_KEY:
    logger.warning("GEMINI_API_KEY is not set. API calls will fail.")

# Native google-genai client initialization
# This will automatically pick up GEMINI_API_KEY from os.environ if available, 
# but we explicitly pass it for clarity and safety.
client = genai.Client(api_key=settings.GEMINI_API_KEY) if settings.GEMINI_API_KEY else None

def is_rate_limit(exception: Exception) -> bool:
    return "429" in str(exception) or "RESOURCE_EXHAUSTED" in str(exception)

@retry(
    retry=retry_if_exception(is_rate_limit),
    wait=wait_exponential(multiplier=2, min=5, max=60),
    stop=stop_after_attempt(8),
    reraise=True
)
async def generate_insights(prompt: str) -> Dict[str, Any]:
    """
    Calls the Gemini API to generate structured JSON insights based on the prompt.
    """
    if not client:
        raise ValueError("GEMINI_API_KEY is not configured in the environment.")

    # We shift to gemini-flash-latest which is confirmed to have quota available for this account
    model_name = 'gemini-flash-latest'

    instructions = """
You are an expert systems analyst. Analyze the provided text and extract insights.
Return ONLY a valid JSON object matching this exact structure:
{
  "summary": "<2-3 sentence explanation of the specific text>",
  "keywords": ["<5-7 relevant keywords>"],
  "sentiment": "<MUST be one of: positive, neutral, negative>",
  "use_cases": ["<Exactly 3 practical use cases or applications implied by the text>"],
  "difficulty": "<MUST be one of: easy, medium, hard depending on comprehension level>"
}
Ensure there is NO extra text, comments, or markdown tags.
"""
    
    full_prompt = f"{instructions}\n\nText to analyze:\n{prompt}"

    try:
        # We configure the model generation to strictly output `application/json`
        config = types.GenerateContentConfig(
            response_mime_type="application/json"
        )
        
        response = await client.aio.models.generate_content(
            model=model_name,
            contents=full_prompt,
            config=config
        )
        
        parsed_json = json.loads(response.text)
        return parsed_json
        
    except json.JSONDecodeError as e:
        logger.error(f"JSON Parsing Error: {e} - Raw Response: {response.text}")
        raise RuntimeError("LLM response could not be parsed as valid JSON.")
    except Exception as e:
        logger.error(f"Gemini API Error: {e}")
        raise RuntimeError(f"Error generating insights: {e}")
