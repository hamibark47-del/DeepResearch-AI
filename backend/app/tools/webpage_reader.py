import requests
from bs4 import BeautifulSoup


class WebPageReader:

    def read(self, url: str):

        try:

            headers = {
                "User-Agent": "Mozilla/5.0"
            }

            response = requests.get(
                url,
                headers=headers,
                timeout=10
            )

            soup = BeautifulSoup(response.text, "html.parser")

            paragraphs = soup.find_all("p")

            content = ""

            for paragraph in paragraphs:
                content += paragraph.get_text() + "\n"

            return content[:5000]

        except Exception as e:
            return f"Error reading webpage: {e}"