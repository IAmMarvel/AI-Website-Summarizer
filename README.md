# AI Website Summarizer

Enter a website URL to fetch its page content and generate a short, friendly
Markdown summary using the Groq API.

## Live demo

Deployment to Hugging Face Spaces is pending account authentication.

## Run locally

1. Create and activate a Python virtual environment.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project directory and add your Groq API key:

   ```env
   GROQ_API_KEY=your_groq_api_key
   ```

4. Start the app:

   ```bash
   python app.py
   ```

## Deploy to Hugging Face Spaces

Create a Gradio Space, upload these project files, and add `GROQ_API_KEY` under
the Space's **Settings → Variables and secrets** as a secret. Never commit your
`.env` file or expose the key in the README.
