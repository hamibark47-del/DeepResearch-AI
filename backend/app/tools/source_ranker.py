class SourceRanker:

    TRUSTED_DOMAINS = {
        "ibm.com": 10,
        "microsoft.com": 10,
        "openai.com": 10,
        "anthropic.com": 10,
        "google.com": 10,
        "cloud.google.com": 10,
        "aws.amazon.com": 10,
        "research.google": 10,
        "arxiv.org": 10,
        "nature.com": 10,
        "sciencedirect.com": 10,
        "mit.edu": 10,
        "stanford.edu": 10,
        "cmu.edu": 10,
        "acm.org": 10,
        "ieee.org": 10,

        "reuters.com": 9,
        "techcrunch.com": 9,
        "bbc.com": 9,

        "wikipedia.org": 7,
        "geeksforgeeks.org": 6,
        "medium.com": 5
    }

    def score(self, url: str):

        url = url.lower()

        for domain, score in self.TRUSTED_DOMAINS.items():
            if domain in url:
                return score

        return 1

    def rank(self, results):

        ranked = sorted(
            results,
            key=lambda x: self.score(x.get("href", "")),
            reverse=True
        )

        return ranked