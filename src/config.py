import os
from dotenv import load_dotenv

load_dotenv()

def get_api_key(name: str) -> str:
    """
    Retrieves an API key from environment variables.

    Args:
        name (str): The name of the API key to retrieve (e.g., "GEMINI_API_KEY").

    Returns:
        str: The API key.

    Raises:
        ValueError: If the API key is not found in the environment variables.
    """
    key = os.getenv(name)
    if not key:
        raise ValueError(f"{name} not found in environment variables.")
    return key

# Load all keys at startup to fail fast
GEMINI_API_KEY = get_api_key("GEMINI_API_KEY")
SGAI_API_KEY = get_api_key("SGAI_API_KEY")
SERP_API_KEY = get_api_key("SERP_API_KEY")


LLM_MODEL = os.getenv("LLM_MODEL", "gemini/gemini-2.5-flash")

# Output directory
output_dir = "./ai-ads-output"
os.makedirs(output_dir, exist_ok=True)
