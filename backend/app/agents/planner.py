class PlannerAgent:

    async def create_plan(self, topic: str):

        return {
            "topic": topic,
            "steps": [
                "Understand the topic",
                "Research reliable information",
                "Summarize findings",
                "Generate final answer"
            ]
        }