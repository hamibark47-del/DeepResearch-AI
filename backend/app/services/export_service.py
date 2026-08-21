from pathlib import Path
from datetime import datetime


class ExportService:

    def export_markdown(self, topic: str, report: dict):

        reports_dir = Path("reports")
        reports_dir.mkdir(exist_ok=True)

        filename = topic.lower().replace(" ", "_") + ".md"

        file_path = reports_dir / filename

        markdown = f"""# {topic}

Generated At: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

---

# Executive Summary

{report.get("executive_summary", "")}

---

# Introduction

{report.get("introduction", "")}

---

# Key Findings

{report.get("key_findings", "")}

---

# Latest Developments

{report.get("latest_developments", "")}

---

# Applications

{report.get("applications", "")}

---

# Challenges

{report.get("challenges", "")}

---

# Future Scope

{report.get("future_scope", "")}

---

# Conclusion

{report.get("conclusion", "")}

---

# References

"""

        references = report.get("references", [])

        if isinstance(references, list):

            for source in references:

                markdown += f"""
## {source.get("title", "")}

URL:
{source.get("url", "")}

"""

        else:

            markdown += str(references)

        file_path.write_text(
            markdown,
            encoding="utf-8"
        )

        return str(file_path)


export_service = ExportService()