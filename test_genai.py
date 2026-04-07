import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

def test_gemini():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key or api_key == "your_gemini_key_here":
        print("❌ Error: GEMINI_API_KEY not set in .env")
        return

    client = genai.Client(api_key=api_key)
    
    print("Testing Gemini Text Generation...")
    try:
        response = client.models.generate_content(
            model='gemini-2.0-flash',
            contents='Generate a short visual prompt for a scene: A lonely robot in a futuristic garden.'
        )
        print(f"✅ Text Result: {response.text[:100]}...")
    except Exception as e:
        print(f"❌ Text Generation Failed: {e}")

    print("\nTesting Gemini Image Generation (Imagen)...")
    try:
        # We won't actually save it here to keep it simple, just check if the call works
        # or better, do a test run that saves to /tmp/
        from google.genai import types
        response = client.models.generate_images(
            model='imagen-3.0-generate-002',
            prompt='A futuristic garden, watercolor style',
            config=types.GenerateImagesConfig(
                number_of_images=1,
                aspect_ratio="1:1"
            )
        )
        if response.generated_images:
            print("✅ Image Generation Success!")
        else:
            print("❌ No images returned.")
    except Exception as e:
        print(f"❌ Image Generation Failed: {e}")

if __name__ == "__main__":
    test_gemini()
