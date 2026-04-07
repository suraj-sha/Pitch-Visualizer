# The Pitch Visualizer 🖼

## About
The Pitch Visualizer brings text narrative blocks to life. It segments long paragraphs into structured story beats, expands those beats with LLM-powered prompt engineering to add cinematic flair, and pipes the output into high-quality image generators (DALL-E 3 or Stable Diffusion). The final output forms a beautiful visual storyboard of the user's pitch.

## Tech Stack
| Component | Technology | Why I chose it |
| :--- | :--- | :--- |
| **Backend / Web Server** | Python 3 + Flask | Very low overhead to launch the orchestration engine without heavy configurations. |
| **Logic (Segmentation)** | NLTK | Provides powerful pre-trained sentence boundary detections out of the box. |
| **Logic (Prompt Engineer)**| OpenAI API | Transforms plain descriptions into beautiful visual direction directives. |
| **Logic (Image Generater)**| OpenAI API + HuggingFace API | Supplies robust multi-tier (paid/free) backends for rendering images with implicit failovers. |
| **Styling** | Vanilla CSS Grid | No external component libraries needed, maintains aesthetic goals cleanly. Responsive by default. |

## Setup
1. Clone the repository
2. Create virtual environment:
   - Mac/Linux: `python -m venv venv`
   - Windows: `python -m venv venv`
3. Activate it:
   - Mac/Linux: `source venv/bin/activate`
   - Windows: `venv\Scripts\activate`
4. Install dependencies:
   `pip install -r requirements.txt`
5. Map Environmental Variables:
   - Make a `.env` file locally based on instructions parameters and insert `OPENAI_API_KEY` alongside `HUGGINGFACE_API_KEY`. Be certain to protect API keys when uploading instances online to Git providers.
6. Initialize runtime environments & start backend endpoints locally:
   `python app.py`

## How It Works
1. Custom interface accepts raw blocks of unstructured paragraph text strings via root flask mappings.
2. **`segmenter.py`** divides the narrative mechanically using NLTK boundary detection with recursive string fallback guarantees in case constraints aren't naturally supplied via punctuation contexts safely isolating bounds.
3. **`prompt_engineer.py`** intercepts the text fragments augmenting basic language into robust visual prompts explicitly scaling logic natively directed at text-to-image machine learning pipeline standards.
4. **`image_generator.py`** invokes payload via explicit headers securely over public internet protocols converting standard URLs or raw binary blobs respectively cleanly abstracting implementation handling direct image data storage onto hard-disk local memory contexts structurally formatting representations iteratively.
5. Jinja mappings iterate sequences rendering grid views on the browser via endpoints explicitly tracking parameters.

## Design Decisions
- **LLM Prompt Fallback Handling**: If OpenAI LLM processing errors out natively, standard string interpolations augment logic contexts implicitly keeping workflows moving forward intelligently without causing full 500 error propagation halts.
- **Failover Image Generation**: The Generator actively tracks explicit responses resolving potential failure constraints by explicitly jumping targets implicitly allowing some output renders regardless of service status exceptions (ie. when hugging face endpoint experiences standard latency breaks).
- **Print Context Support Layout Mapping**: Specialized isolated CSS hooks target printer formats implicitly providing distinct render graphs stripping styles ensuring the end user outputs clean white-page layout artifacts organically.
