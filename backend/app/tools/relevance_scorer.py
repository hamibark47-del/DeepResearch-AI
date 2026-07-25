from difflib import SequenceMatcher


class RelevanceScorer:

    def score(self, topic: str, title: str, snippet: str) -> float:
        """
        Returns score between 0 and 100
        """

        text = f"{title} {snippet}".lower()
        topic = topic.lower()

        similarity = SequenceMatcher(
            None,
            topic,
            text
        ).ratio()

        keyword_matches = 0

        for word in topic.split():
            if word in text:
                keyword_matches += 1

        keyword_score = keyword_matches / max(len(topic.split()), 1)

        final_score = (
            similarity * 50 +
            keyword_score * 50
        )

        return round(final_score, 2)