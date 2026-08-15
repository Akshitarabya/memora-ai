import json
import os

from langchain_google_genai import ChatGoogleGenerativeAI


class MemoryExtractor:

    def __init__(self):

        self.llm = ChatGoogleGenerativeAI(
            model="gemini-3.6-flash",
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=0
        )

    def extract(self, message: str):

        prompt = f"""
You are a personal memory extraction system.

Analyze this user message:

"{message}"

Decide whether the message contains useful personal
information that should be remembered for future conversations.

Examples that SHOULD be remembered:
- My name is Akshita.
- I am preparing for software engineering internships.
- I study computer science.
- I prefer Python.
- I am working on a fraud detection project.

Examples that should NOT be remembered:
- What is 2 + 2?
- Hello
- Tell me a joke.
- What is Python?

Return ONLY this JSON:

{{
  "should_remember": true,
  "memory": "short statement about the useful personal information"
}}

OR:

{{
  "should_remember": false,
  "memory": ""
}}
"""

        response = self.llm.invoke(prompt)

        content = response.content

        if isinstance(content, list):
            content = "".join(
                item.get("text", "")
                for item in content
                if isinstance(item, dict)
            )

        content = content.strip()

        # Remove markdown JSON fences if Gemini adds them
        if content.startswith("```"):
            content = content.replace("```json", "")
            content = content.replace("```", "")
            content = content.strip()

        try:
            return json.loads(content)

        except json.JSONDecodeError:
            return {
                "should_remember": False,
                "memory": ""
            }