# Error-Message Bioinformatics Assistant

## What it does
This app collects messy AI generated text from users and edits it by removing excessive symbols such as hyphens, slashes and quotes. It also rewrites the text in a user specified tone while making sure the meaning of the text reamins the same.

## Who it is for
Students and professionals who use AI tools and need to humanise it's output.

## How it works
1. The browser sends the original text and the user specfied tone to the app.
2. The app applies predefined rules to remove excessive symbols, sends cleaned text to Google's Gemini model with a system prompt that guides it to rewrite the text according to the specified tone without changing the meaning og the text.
3. Gemini generates a reply.
4. The app converts the reply from Markdown to HTML and displays it.

No model was trained for this project. It uses an existing model through the Gemini API.

## Tools used
- Python
- Flask (web app)
- Regular expressions, Python's `re` library (removes formatting)
- Gemini API (rewrites the text in the chosen tone)
- python-dotenv (loads the API key)
- Gunicorn (runs the app on the server)
- HTML (web page)
- Render (hosting)

## Files
- `app.py`: the web application
- `templates/index.html`: the web page
- `clean.py`: an earlier command-line version
- `requirements.txt`: the libraries needed

## Limitations
## Limitations
- The AI may change the meaning. This happended a few times in testing.
- The creative tone adds imagery and is not suited to scientific writing.
- The cleaning rules only catch certain patterns, and may damage code, such as comment lines starting with # or paths containing **.
- Users should compare the result with their original text.
- Text is sent to Google, so it should not contain private information.
- It may fail when Gemini is busy or the free limit is reached.
- The free hosting is slow to wake after being idle.

## Live app
https://ai-text-editor-802p.onrender.com/