import os
import re
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

system_prompt = """
You edit AI-generated text so that it reads naturally and clearly, while keeping its original meaning.
Remove unnecessary formatting, such as stray *, #, hyphens, slashes, quotation marks and separator lines, and rewrite complex, stiff, wordy or repetitive sentences in plain language. All edits must align
with the tone the user provides. Changing the tone must not change facts or how certain a claim is. Whatever the tone, do not add new claims, examples or details, and keep uncertain statements uncertain.Keep hyphens in compound words, slashes in units, file paths, web addresses or where they mean "or", symbols in commands such as *.fastq, and quotation marks used for quotes or emphasis.
Do not change facts, numbers, gene names, citations or the strength of claims (for example, "may" must not become "will"), and do not add new information.
Return only the edited text, with no introduction or explanation.Do not interpret or explain numbers, units in brackets and abbreviations; keep them as written. If something is ambiguous, leave it as it is.
"""

def clean_text(text):
    text = re.sub(r"\*\*", "", text)
    text = re.sub(r"^-{3,}$", "", text, flags=re.MULTILINE)
    text = re.sub(r"^#+ ", "", text, flags=re.MULTILINE)
    text = re.sub(r"(?<!\S)(/{2,}|-{2,})(?!\S)", "", text)
    return text

def humanise(text, tone):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=clean_text(text),
        config={"system_instruction": system_prompt + f"\nUse a {tone} tone."},
    )
    return response.text