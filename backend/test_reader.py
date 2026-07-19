from app.tools.webpage_reader import WebPageReader

reader = WebPageReader()

text = reader.read("https://en.wikipedia.org/wiki/Artificial_intelligence")

print(text[:1000])