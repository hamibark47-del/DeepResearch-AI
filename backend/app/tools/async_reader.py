import asyncio


class AsyncReader:

    async def read_page(self, reader, title, url):

        print(f"🌍 Reading : {url}")

        content = await asyncio.to_thread(
            reader.read,
            url
        )

        if not content:
            return None

        if content.startswith("Error"):
            return None

        if len(content) < 600:
            return None

        return {
            "title": title,
            "url": url,
            "content": content,
        }

    async def read_multiple(self, reader, web_results):

        tasks = []

        for result in web_results:

            title = result.get("title", "")
            url = result.get("href", "")

            if not url:
                continue

            tasks.append(
                self.read_page(
                    reader,
                    title,
                    url,
                )
            )

        pages = await asyncio.gather(*tasks)

        return [page for page in pages if page]