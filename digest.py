import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI
from pypdf import PdfReader

load_dotenv()
client = OpenAI(api_key=os.environ["OPENAI_API_KEY"], base_url=os.environ["OPENAI_BASE_URL"])


def read_pdf(path: Path) -> str:
    return "\n".join(page.extract_text() or "" for page in PdfReader(path).pages)[:6000]


def digest(folder: str) -> None:
    texts = [f"## {p.name}\n{read_pdf(p)}" for p in sorted(Path(folder).glob("*.pdf"))]
    if not texts:
        print("no invoices found")
        return
    resp = client.chat.completions.create(
        model=os.environ.get("MODEL", "gpt-4o-mini"),
        messages=[
            {"role": "system", "content": "Summarize invoices: vendor, total, due date, anything unusual."},
            {"role": "user", "content": "\n\n".join(texts)},
        ],
    )
    print(resp.choices[0].message.content)


if __name__ == "__main__":
    digest(sys.argv[1] if len(sys.argv) > 1 else "./invoices")
