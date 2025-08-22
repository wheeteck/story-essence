import json
import os
import google.generativeai as genai

# Set up Google API key
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

DB_FILE = "story_essence.json"

def get_stories():
    """Retrieves all stories from the JSON database."""
    try:
        with open(DB_FILE, "r") as f:
            data = json.load(f)
        return data.get("stories", [])
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def add_story(text, category):
    """Adds a new story to the JSON database."""
    stories = get_stories()
    stories.append({"text": text, "category": category})

    with open(DB_FILE, "w") as f:
        json.dump({"stories": stories}, f, indent=2)

def generate_story(prompt, platform):
    """Generates a new story using the Google Gemini API."""
    stories = get_stories()
    if not stories:
        context = "No stories available."
    else:
        context = "\n".join([f"- {s['text']} ({s['category']})" for s in stories])

    model = genai.GenerativeModel('gemini-pro')

    full_prompt = f"""
Here is a collection of stories that form our brand's essence:
{context}

Based on this essence, please generate a new, original piece of content for the following prompt.
The content should be tailored for the specified platform.

Prompt: "{prompt}"
Platform: {platform}
"""

    try:
        response = model.generate_content(full_prompt)
        return response.text.strip()
    except Exception as e:
        return f"An error occurred: {e}"
