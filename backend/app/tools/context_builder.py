class ContextBuilder:

    def build(self, webpages):

        context = ""

        for index, page in enumerate(webpages, start=1):

            context += f"""
================ ARTICLE {index} ================

TITLE:
{page['title']}

SOURCE:
{page['url']}

CONTENT:
{page['content'][:2500]}

===============================================

"""

        return context


builder = ContextBuilder()


def build_context(webpages):
    return builder.build(webpages)