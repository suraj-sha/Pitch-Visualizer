"""
prompt_engineer.py
Enhances basic narrative text into rich visual image generation prompts using Google's Gemini LLM.
"""

import os
from google import genai

AVAILABLE_STYLES = [
    "photorealistic",
    "digital art",
    "watercolor painting", 
    "cinematic film still",
    "comic book illustration",
    "minimalist flat design"
]

class PromptEngineer:
    """
    Enhances simple sentences into descriptive, visually concrete prompts.
    """
    def __init__(self):
        """
        Loads the Google GenAI client. Relies on os.environ to host GEMINI_API_KEY.
        """
        try:
            api_key = os.environ.get("GEMINI_API_KEY")
            if api_key and api_key != "your_gemini_key_here":
                self.client = genai.Client(api_key=api_key)
            else:
                print("Warning: GEMINI_API_KEY not set or is placeholder.")
                self.client = None
        except Exception as e:
            print(f"Warning: Failed to initialize Google GenAI client: {e}")
            self.client = None

    def enhance(self, segment_text: str, style: str = "photorealistic", context=None) -> str:
        """
        Enhances the prompt using the Gemini API.
        
        Args:
            segment_text (str): The scene description.
            style (str): The visual style requested.
            context: Included for compatibility if needed.
            
        Returns:
            str: The enriched visual prompt.
        """
        if not self.client:
            return self.enhance_without_llm(segment_text, style)
            
        system_prompt = """
        You are a creative director and visual storytelling expert. 
        Your job is to transform a plain sentence into a rich, detailed, 
        and visually imaginative prompt for an AI image generator like Imagen or DALL-E.
        
        Rules:
        - Always describe the scene, lighting, mood, and composition
        - Include the visual style requested by the user
        - Keep it under 150 words
        - Never use abstract concepts — make everything visual and concrete
        - Output ONLY the enhanced prompt, nothing else
        """
        
        user_prompt = f"""
        Original sentence: "{segment_text}"
        Requested style: {style}
        
        Transform this into a vivid image generation prompt.
        """
        
        try:
            response = self.client.models.generate_content(
                model='gemini-2.0-flash',
                config={'system_instruction': system_prompt},
                contents=user_prompt
            )
            return response.text.strip()
        except Exception as e:
            print(f"Gemini API error during enhancement: {e}")
            return self.enhance_without_llm(segment_text, style)

    def enhance_without_llm(self, segment_text: str, style: str) -> str:
        """
        Fallback string templater if LLM API is unavailable.
        """
        return f"A {style} scene depicting {segment_text}, dramatic lighting, high detail, professional composition"
