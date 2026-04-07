"""
segmenter.py
Breaks a block of narrative text into distinct scenes/segments.
"""

import nltk
import re

# Robust NLTK resources handling
def ensure_nltk_resources():
    try:
        # Check if already available to avoid network delays
        nltk.data.find('tokenizers/punkt')
    except (LookupError, Exception):
        try:
            print("Downloading NLTK punkt tokenizer...")
            nltk.download('punkt', quiet=True)
        except Exception as e:
            print(f"Warning: Failed to download NLTK data: {e}")

class TextSegmenter:
    """
    Handles segmenting raw narrative text into actionable scenes.
    """
    def segment(self, text: str) -> list:
        """
        Segments the input text into a list of dictionaries with index and text.
        
        Args:
            text (str): The narrative text to segment.
            
        Returns:
            list: List of dicts, format: [{"index": int, "text": str}]
        """
        if not text or not text.strip():
            return []
            
        # 1. Ensure resources are available without blocking top-level import
        ensure_nltk_resources()
        
        # 2. Use nltk to tokenize sentences
        try:
            sentences = nltk.sent_tokenize(text)
        except Exception as e:
            print(f"Warning: NLTK tokenize failed ({e}), using simple split.")
            sentences = [s + "." for s in text.split(".") if s.strip()]
            
        # 2. If fewer than 3, fallback splitting to create granular segments
        if len(sentences) < 3:
            # Split on commas, semicolons, or conjunctions to artificially force at least 3
            pattern = re.compile(r',\s*|\s+and\s+|\s+but\s+|\s+or\s+|;\s*')
            sentences = pattern.split(text)
            
        # 3. Clean each segment and attach index
        segments = []
        index = 1
        for s in sentences:
            clean_s = s.strip()
            if clean_s:
                segments.append({
                    "index": index,
                    "text": clean_s
                })
                index += 1
                
        return segments
