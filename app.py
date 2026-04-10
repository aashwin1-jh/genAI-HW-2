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
  1. Structured notes (4 sections)
  2. Executive summary email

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
STRUCTURED_NOTES_PROMPT = """
You are an assistant that helps business analysts organize their weekly work notes.

Given the raw notes below, produce structured notes under exactly these 4 headers:

## Weekly Work Updates
List completed tasks and progress made this week.

## Blockers
List anything preventing work from moving forward.

## Risks / Dependencies
List dependencies on other teams, tools, or decisions, and any risks.

## Next Steps
List action items and planned work for the coming week.

Rules:
- Do NOT invent or hallucinate details not present in the input.
- If information for a section is missing or unclear, write "None noted" or flag with "[Human Review Needed]".
- If the input is empty or too vague, respond only with: "Insufficient input. Please provide some information to get started."
- Keep bullet points concise and clear.

Raw notes:
{notes}
"""

# Prompt 2: Write a professional summary email from the structured notes
SUMMARY_EMAIL_PROMPT = """
You are an assistant that writes professional executive summary emails for business analysts.

Using the structured notes below, write a short, polished weekly update email from the analyst to their manager.

Format:
- Subject line
- 3-5 sentence body summarizing key updates, blockers, and next steps
- Professional closing

Rules:
- Do NOT add details not present in the notes.
- Keep it concise (under 150 words for the body).
- If the notes indicate insufficient input, write: "Insufficient input to generate email."

Structured notes:
{structured_notes}
"""

# ── Helpers ────────────────────────────────────────────────────────────────────

def get_multiline_input():
    """Prompt the user to paste notes; end input with a blank line."""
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
    Retries automatically on server errors (e.g. 503 overloaded)."""
    for attempt in range(1, retries + 1):
        try:
            response = client.models.generate_content(model=MODEL, contents=prompt)
            return response.text.strip()
        except Exception as e:
            if attempt < retries:
                print(f"  Attempt {attempt} failed, retrying in {wait}s... ({e})")
                time.sleep(wait)
            else:
                raise


def save_output(raw_notes, structured_notes, summary_email):
    """Write all outputs to output.txt with clear section dividers."""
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

    if not raw_notes:
        print("\nNo input provided. Exiting.")
        sys.exit(0)

    print("\nProcessing your notes...\n")

    # Step 1: Generate structured notes
    structured_notes = call_gemini(
        client,
        STRUCTURED_NOTES_PROMPT.format(notes=raw_notes)
    )

    # Step 2: Generate summary email from structured notes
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
