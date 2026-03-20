import requests
import json

def call_llm(prompt):
    """
    Connects to the local Ollama instance to process the prompt.
    Model: qwen2.5-coder:7b
    """
    url = "http://localhost:11434/api/generate"
    
    payload = {
        "model": "qwen2.5-coder:7b",
        "prompt": prompt,
        "stream": False  # We want the full response at once, not word-by-word
    }

    try:
        response = requests.post(url, json=payload)
        response.raise_for_status() # Check for errors
        
        # Extract the text from Ollama's JSON response
        return response.json().get("response", "Error: No response from LLM")
    
    except Exception as e:
        return f"Connection Error: {str(e)}. Make sure Ollama is running!"