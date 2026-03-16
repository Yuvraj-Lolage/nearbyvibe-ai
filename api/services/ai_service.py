import requests
import json
import os
import re

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

def analyze_mood(mood):

    prompt = f"""
    A user is feeling: {mood}

    Suggest 5 activity categories suitable for this mood.
    Use categories compatible with Google Places API.

    OUTPUT FORMAT:
    5 activity categories only that is compatable with Google Places API afterward related places can be searched this is one like constraint in a JSON array format. 
    No explanations, no extra text, just the JSON array.
    Return only JSON array.

    Example:
    ["cafe","park","movie_theater"]
    """

    response = requests.post(
    "https://openrouter.ai/api/v1/chat/completions",
    headers={
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    },
    json={
        "model": "meta-llama/llama-3-8b-instruct",
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }
)

    data = response.json()
    print("OpenRouter response:", data)
    # text = data["choices"][0]["message"]["content"]

    # try:
    #     activities = json.loads(text)
    # except:
    #     activities = ["cafe","park","restaurant"]

    # return activities
    text = data["choices"][0]["message"]["content"]
    
    print("Raw text response:", text)

    # extract JSON array from the text
    match = re.search(r"\[.*?\]", text, re.DOTALL)

    print("Extracted JSON array:", match.group() if match else "No match found")
    if match:
        return json.loads(match.group())
    else:
        return ["Test1","Test2","Test3"]