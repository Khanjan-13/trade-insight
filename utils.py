def generate_markdown_report(sector: str, analysis: str) -> str:
    return f"""
# Market Analysis Report

## Sector: {sector.capitalize()}

### Trade Insights

{analysis}

---

_Report generated automatically by Khanjan's API _
"""

def save_report_to_file(sector: str, content: str):
    filename = f"{sector.lower()}_report.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
