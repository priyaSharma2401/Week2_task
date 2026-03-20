import os
from genai.llm import call_llm

def get_context():
    with open("knowledge_base/complexity_matrix.md", "r") as f:
        return f.read()

def estimate_task(ticket_text):
    context = get_context() # RETRIEVAL
    prompt = f"""
    Use the following Complexity Standards:
    {context}
    Task to Estimate this ticket: {ticket_text}
    
    Output: Breakdown, Hours, Story Point (Fibonacci), and Risk.
    """
    return call_llm(prompt) # GENERATION