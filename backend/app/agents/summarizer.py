from app.services.llm import ask_llm


class SummarizerAgent:

    async def summarize(self, text: str):

        system_prompt = """
You are an expert summarizer.

Summarize the research into concise professional notes.

Keep:
- Important facts
- Latest developments
- Key conclusions

Do not remove important information.
"""

        user_prompt = f"""
Summarize the following research report:

{text}
"""

        return ask_llm(system_prompt, user_prompt)