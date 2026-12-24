# AI Website Summarizer

Enter a website URL to fetch its page content and generate a short, friendly
Markdown summary using the Groq API.

## Repository

[GitHub repository](https://github.com/IAmMarvel/AI-Website-Summarizer)

## Live demo

- [Combined app: Website Summarizer, Smart Shop Assistant, and LLM Arena](https://llm-arena-n1f4.onrender.com)
- [Standalone Website Summarizer](https://ai-website-summarizer-k7iz.onrender.com)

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

   This opens the Website Summarizer, Smart Shop Assistant, and LLM Arena as
   tabs. To run the Arena on its own instead:

   ```bash
   python arena_app.py
   ```

## Deploy to Render

Deploy the combined app as a **Web Service** on Render using `python app.py`.
To keep a separate Arena service, use `python arena_app.py` for that service.
For either service, set the build command to `pip install -r requirements.txt`,
choose the **Free** instance type, and add `GROQ_API_KEY` as an environment
variable.

Render's free web services spin down after inactivity and may take about a
minute to start again. Never commit your `.env` file or expose the key in the
README.
