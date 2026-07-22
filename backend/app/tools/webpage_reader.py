import requests
import trafilatura


class WebPageReader:

    def read(self, url: str):

        try:

            headers = {
                "User-Agent": (
                    "Mozilla/5.0 "
                    "(Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 "
                    "(KHTML, like Gecko) "
                    "Chrome/138.0 Safari/537.36"
                )
            }

            response = requests.get(
                url,
                headers=headers,
                timeout=15
            )

            downloaded = response.text

            extracted = trafilatura.extract(
                downloaded,
                include_comments=False,
                include_tables=True,
                include_links=False
            )

            if extracted:

                print("✅ Article Extracted")

                return extracted[:8000]

            return "Error: Could not extract article."

        except Exception as e:

            return f"Error reading webpage: {e}"