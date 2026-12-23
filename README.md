# AI Website Summarizer

Enter a website URL to fetch its page content and generate a short, friendly
Markdown summary using the Groq API.

## Repository

[GitHub repository](https://github.com/IAmMarvel/AI-Website-Summarizer)

## Live demo

[Open the live app](https://ai-website-summarizer-k7iz.onrender.com)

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

## Deploy to Render

1. Create a **Web Service** on Render and connect the GitHub repository above.
2. Set the build command to `pip install -r requirements.txt` and the start
   command to `python app.py`.
3. Choose the **Free** instance type.
4. Add `GROQ_API_KEY` as an environment variable, then deploy.

Render's free web services spin down after inactivity and may take about a
minute to start again. Never commit your `.env` file or expose the key in the
README.
