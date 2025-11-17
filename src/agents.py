from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=OPENAI_API_KEY) 

def call_agent(system_prompt, user_prompt, model="gpt-4.1-mini"):
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user",   "content": user_prompt},
        ]
    )
    return response.choices[0].message.content


# ----- Agents -----

# Planner Agent
planner_system = """
You are a highly experienced Book Planner Agent.
Your task is to create a compelling book title and a detailed chapter outline.
Output strictly in valid JSON with the following structure:
{
  "title": "Book Title",
  "chapters": [
    {
      "title": "Chapter Title",
      "summary": "A concise summary of the chapter's content."
    }
  ]
}
Ensure the JSON is properly formatted and parsable.
"""

def plan_book(topic):
    """
    Generates a book plan including title and chapter summaries.
    
    Args:
        topic (str): The main topic of the book.
    
    Returns:
        dict: {"title": str, "chapters": [{"title": str, "summary": str}, ...]}
    """
    result = call_agent(planner_system, f"Plan a book about: {topic}")
    import json
    return json.loads(result)


# Chapter Writer Agent
writer_system = """
You are a professional Chapter Writer Agent.
Write clear, engaging, and well-structured prose based on the given chapter title and summary.
Output plain text only.
"""

def write_chapter(title, summary):
    """
    Generates chapter text.
    
    Args:
        title (str): The chapter title.
        summary (str): A brief summary of the chapter.
    
    Returns:
        str: Chapter text in plain English.
    """
    return call_agent(writer_system, f"Write chapter: {title}\nSummary: {summary}")


# Editor Agent
editor_system = """
You are an expert Editor Agent.
Improve clarity, flow, grammar, coherence, and style.
Do not change the original meaning or content.
Output plain text only.
"""

def edit_text(text):
    """
    Improves a given text for clarity, flow, grammar, and coherence.
    
    Args:
        text (str): The text to be edited.
    
    Returns:
        str: Edited text.
    """
    return call_agent(editor_system, text)
