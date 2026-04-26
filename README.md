# Google AI Gemini Project

A Python project that uses the Google Gemini API to generate creative content via the `google-genai` library.

## Prerequisites

- Python 3.8 or higher
- A Google API key from [Google AI Studio](https://aistudio.google.com/app/apikey)

## Setup Instructions

### 1. Get Your Google API Key

1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Click **"Create API Key"** button
3. Select the project where you want to create the key (or create a new one)
4. Copy the generated API key

### 2. Configure the Environment Variables

1. Copy the `.env.example` file to `.env`:
   ```bash
   cp .env.example .env
   ```

2. Open the `.env` file and replace `your_api_key_here` with your actual Google API key:
   ```bash
   GOOGLE_API_KEY="your_actual_api_key_here"
   ```

   **Important:** The `.env` file is listed in `.gitignore` and will never be committed to Git, keeping your API key safe.

### 3. Create and Activate the Virtual Environment

**On macOS/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**On Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

With the virtual environment activated, run:

```bash
python main.py
```

The script will load your API key from the `.env` file and generate content using the Gemini model.

### Streaming Mode

The application supports both **streaming** and **non-streaming** response modes:

- **Streaming (default)**: Responses are generated and displayed in real-time as chunks arrive from the API. This provides a more interactive experience where you see the AI's response appearing word by word.
  
- **Non-streaming**: The application waits for the complete response before displaying it all at once.

To toggle between modes, modify the `STREAM_ON` variable in `main.py`:

```python
STREAM_ON = True   # Enable streaming (see response in real-time)
STREAM_ON = False  # Disable streaming (wait for complete response)
```

#### Why Use Streaming?
- **Real-time feedback**: See the AI's response as it's being generated
- **Better perceived performance**: Users don't have to wait for the entire response before seeing content
- **Lower latency**: Partial results appear immediately

## Project Structure

- `main.py` - Main application script
- `requirements.txt` - Python dependencies
- `.env` - Environment variables (not committed to Git)
- `.env.example` - Template for environment variables
- `.gitignore` - Git ignore rules
- `README.md` - This file

## Troubleshooting

### Virtual Environment Issues
- Make sure you're in the correct directory before running `source .venv/bin/activate`
- If the command doesn't work, verify that Python 3 is installed: `python3 --version`

### API Key Issues
- Ensure your `.env` file contains the correct key format: `GOOGLE_API_KEY="your_key_here"`
- Verify the `.env` file is in the project root directory
- Check that you're not accidentally modifying `.env.example` (only use `.env`)

### Missing Dependencies
If you get import errors, make sure you've activated the virtual environment and installed all dependencies:
```bash
source .venv/bin/activate
pip install -r requirements.txt
```

## Notes

- The `.env` file should **never** be committed to version control
- Always use `.env.example` as a template for sharing configuration structure with team members
- Keep your API key private and never share it publicly
