import google.generativeai as genai
from app.config import settings
import asyncio

genai.configure(api_key=settings.GEMINI_API_KEY)

model = genai.GenerativeModel(settings.GEMINI_MODEL)


async def call_llm(prompt: str) -> str:
    # Gemini SDK is sync, so run in thread
    response = await asyncio.to_thread(
        model.generate_content,
        prompt
    )

    return response.text