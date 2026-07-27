import re


class ReportParser:

    def parse(self, report: str):

        sections = {
            "executive_summary": "",
            "introduction": "",
            "key_findings": "",
            "latest_developments": "",
            "applications": "",
            "challenges": "",
            "future_scope": "",
            "conclusion": "",
            "references": ""
        }

        current = None

        for line in report.splitlines():

            text = line.strip()

            if text.lower().startswith("# executive summary"):
                current = "executive_summary"
                continue

            elif text.lower().startswith("# introduction"):
                current = "introduction"
                continue

            elif text.lower().startswith("# key findings"):
                current = "key_findings"
                continue

            elif text.lower().startswith("# latest developments"):
                current = "latest_developments"
                continue

            elif text.lower().startswith("# applications"):
                current = "applications"
                continue

            elif text.lower().startswith("# challenges"):
                current = "challenges"
                continue

            elif text.lower().startswith("# future scope"):
                current = "future_scope"
                continue

            elif text.lower().startswith("# conclusion"):
                current = "conclusion"
                continue

            elif text.lower().startswith("# references"):
                current = "references"
                continue

            if current:
                sections[current] += line + "\n"

        # Remove extra spaces
        for key in sections:
            sections[key] = sections[key].strip()

        # ===========================
        # Convert References -> JSON
        # ===========================

        references = []

        ref_text = sections["references"]

        blocks = re.split(r"Source\s+\d+", ref_text)

        for block in blocks:

            block = block.strip()

            # Skip empty blocks
            if not block:
                continue

            # Skip invalid blocks
            if "Title:" not in block or "URL:" not in block:
                continue

            title_match = re.search(
                r"Title:\s*(.*)",
                block
            )

            url_match = re.search(
                r"URL:\s*(.*)",
                block
            )

            # Only append valid references
            if title_match and url_match:

                references.append(
                    {
                        "title": title_match.group(1).strip(),
                        "url": url_match.group(1).strip()
                    }
                )

        sections["references"] = references

        return sections


parser = ReportParser()


def parse_report(report: str):
    return parser.parse(report)