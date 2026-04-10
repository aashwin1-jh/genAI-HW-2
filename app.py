# /// script
# requires-python = ">=3.9"
# dependencies = [
#   "google-genai",
# ]
# ///

"""
Weekly Update Workflow - Prototype
====================================
Converts raw weekly work notes into:
  1. Structured notes (Weekly Work Updates, Blockers, Risks/Dependencies, Next Steps)
  2. Executive summary email (under 120 words)

HOW TO RUN:
-----------
1. Install uv (if not already installed):
      curl -LsSf https://astral.sh/uv/install.sh | sh

   Then restart your terminal and verify:
      uv --version

2. Get a free Google AI Studio API key at:
      https://aistudio.google.com/apikey

3. Set your API key:
      export GEMINI_API_KEY="your_api_key_here"

4. Run the script (uv handles all dependencies automatically):
      uv run app.py

5. Paste your raw weekly notes when prompted, then press Enter twice to submit.

6. Outputs are printed to the terminal and saved to output.txt
"""

import os
import sys
import time
import datetime
from google import genai

# ── Configuration ──────────────────────────────────────────────────────────────

MODEL = "gemini-2.5-flash"

# ── Prompts ────────────────────────────────────────────────────────────────────

# Prompt 1: Organize raw notes into 4 structured sections
STRUCTURED_NOTES_PROMPT = """You are an assistant that organizes raw weekly work notes for business analysts.

Given the raw notes below, produce structured notes under exactly these 4 headers:

## Weekly Work Updates
## Blockers
## Risks / Dependencies
## Next Steps

Rules:
1. ONLY use information explicitly stated in the input. Do NOT infer, assume, or hallucinate any details.
2. Do NOT infer deadlines, ownership, or intent unless explicitly stated.
3. If information for a section is missing, write "Unclear" for that section.
4. If ownership is ambiguous (e.g. "Mary might..."), do NOT assign ownership. Write the task and add "[Human Review Needed]".
5. If wording is ambiguous or vague, add "[Human Review Needed]" next to that item.
6. If a deadline is mentioned but not confirmed, write it as stated and add "[Human Review Needed]".
7. Keep bullet points concise and consistent.
8. If the input contains messy shorthand, clean it up but flag anything uncertain with "[Human Review Needed]". List missing information as follow-up items under Next Steps.
9. If the input is empty or completely unusable, respond ONLY with: "Insufficient input. Please provide some information to get started."

Raw notes:
{notes}
"""

# Prompt 2: Write a professional summary email from the structured notes
SUMMARY_EMAIL_PROMPT = """You are an assistant that writes executive summary emails for business analysts.

Using the structured notes below, write a weekly update email from the analyst to their manager.

Format:
- Subject line (starting with "Subject:")
- Greeting
- Body: 3-5 sentences summarizing key updates, blockers, and next steps
- Professional closing with name placeholder

Rules:
1. ONLY use information from the structured notes. Do NOT add any new details.
2. Keep the body under 120 words.
3. If items have "[Human Review Needed]", mention that some items need manager review.
4. If the notes say "Insufficient input", respond ONLY with: "Insufficient input to generate email."
5. Keep tone professional and concise.

Structured notes:
{structured_notes}
"""

# ── Helper Functions ───────────────────────────────────────────────────────────

def get_multiline_input():
    """Prompt user to paste raw weekly notes.
    Input ends when user presses Enter on a blank line."""
    print("\nPaste your raw weekly notes below.")
    print("Press Enter twice (blank line) when done:\n")
    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)
    return "\n".join(lines).strip()


def call_gemini(client, prompt, retries=3, wait=10):
    """Send a prompt to Gemini and return the response text.
    Retries up to 3 times on server errors (e.g. 503 overloaded)."""
    for attempt in range(1, retries + 1):
        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=prompt
            )
            return response.text.strip()
        except Exception as e:
            if attempt < retries:
                print(f"  Attempt {attempt} failed, retrying in {wait}s... ({e})")
                time.sleep(wait)
            else:
                raise


def save_output(raw_notes, structured_notes, summary_email):
    """Save raw input and both outputs to output.txt with clear section dividers."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    divider = "=" * 60

    content = f"""Weekly Update Workflow Output
Generated: {timestamp}
{divider}

INPUT: RAW NOTES
{divider}
{raw_notes}

{divider}
OUTPUT 1: STRUCTURED NOTES
{divider}
{structured_notes}

{divider}
OUTPUT 2: EXECUTIVE SUMMARY EMAIL
{divider}
{summary_email}

{divider}
"""
    with open("output.txt", "w") as f:
        f.write(content)
    print("\n[Output saved to output.txt]")


# ── Main ───────────────────────────────────────────────────────────────────────

def main():
    # Load API key from environment variable
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY environment variable not set.")
        print("Run: export GEMINI_API_KEY='your_api_key_here'")
        sys.exit(1)

    # Initialize Gemini client
    client = genai.Client(api_key=api_key)

    # Get raw notes from user
    raw_notes = get_multiline_input()

    # Handle empty input without calling the API
    if not raw_notes:
        empty_msg = "Insufficient input. Please provide some information to get started."
        email_msg = "Insufficient input to generate email."

        divider = "=" * 60
        print(f"\n{divider}")
        print("OUTPUT 1: STRUCTURED NOTES")
        print(f"{divider}")
        print(empty_msg)

        print(f"\n{divider}")
        print("OUTPUT 2: EXECUTIVE SUMMARY EMAIL")
        print(f"{divider}")
        print(email_msg)

        save_output("(empty)", empty_msg, email_msg)
        sys.exit(0)

    print("\nProcessing your notes...\n")

    # Step 1: Generate structured notes from raw input
    structured_notes = call_gemini(
        client,
        STRUCTURED_NOTES_PROMPT.format(notes=raw_notes)
    )

    # Step 2: Generate executive summary email from structured notes
    summary_email = call_gemini(
        client,
        SUMMARY_EMAIL_PROMPT.format(structured_notes=structured_notes)
    )

    # Print outputs to terminal in clear sections
    divider = "=" * 60
    print(f"{divider}")
    print("OUTPUT 1: STRUCTURED NOTES")
    print(f"{divider}")
    print(structured_notes)

    print(f"\n{divider}")
    print("OUTPUT 2: EXECUTIVE SUMMARY EMAIL")
    print(f"{divider}")
    print(summary_email)

    # Save everything to output.txt
    save_output(raw_notes, structured_notes, summary_email)


if __name__ == "__main__":
    main()
