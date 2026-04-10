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
STRUCTURED_NOTES_PROMPT = """You are an assistant that helps business analysts organize their raw weekly work notes into a clean, structured format.

Given the raw notes below, produce structured notes under exactly these 4 headers:

## Weekly Work Updates
- List completed tasks and progress made this week.

## Blockers
- List anything preventing work from moving forward.

## Risks / Dependencies
- List dependencies on other teams, tools, or decisions, and any risks.

## Next Steps
- List action items and planned work for the coming week.
- Include any items that need follow-up or clarification as follow-ups here.

Rules you MUST follow:
1. NEVER invent, assume, or hallucinate details not explicitly stated in the input.
2. If information for a section is missing or unclear, write "None noted" for that section.
3. If ownership of a task is ambiguous (e.g. "Mary might handle..."), do NOT assign ownership. Instead flag it with "[Human Review Needed]".
4. If a deadline or timeline is not confirmed, note it as unclear and flag with "[Human Review Needed]".
5. If the input is vague, use "[Human Review Needed]" for any unclear items, keep tone professional but generic, and do NOT over-interpret.
6. If the input contains messy shorthand, interpret it reasonably but flag anything uncertain with "[Human Review Needed]" and list missing data as follow-up items under Next Steps.
7. If the input is completely empty, respond ONLY with: "Insufficient input. Please provide some information to get started."

Raw notes:
{notes}
"""

# Prompt 2: Write a professional summary email from the structured notes
SUMMARY_EMAIL_PROMPT = """You are an assistant that writes professional executive summary emails for business analysts.

Using the structured notes below, write a short, polished weekly update email from the analyst to their manager.

Format:
- Subject line (starting with "Subject:")
- Greeting
- 3-5 sentence body summarizing key updates, blockers, and next steps
- Professional closing with name placeholder

Rules you MUST follow:
1. NEVER add details not present in the structured notes.
2. Keep the body concise (under 150 words).
3. If the structured notes say "Insufficient input", respond ONLY with: "Insufficient input to generate email."
4. If items are flagged with "[Human Review Needed]", mention in the email that some items require manager review.
5. Keep the tone professional but not overly formal.

Structured notes:
{structured_notes}
"""

# ── Helper Functions ───────────────────────────────────────────────────────────

def get_multiline_input():
    """Prompt the user to paste their raw weekly notes.
    Input ends when the user presses Enter on a blank line."""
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
    """Write the raw input and both outputs to output.txt with clear section dividers."""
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

    # Handle empty input directly without calling the API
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

    # Step 2: Generate executive summary email from the structured notes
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
