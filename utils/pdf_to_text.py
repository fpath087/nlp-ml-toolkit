#PDF to Text converter
import pdfplumber

with pdfplumber.open('/Users/ferdouspathan/Downloads/budget-2025.pdf') as pdf:
    text = ""
    for page in pdf.pages:
        extracted = page.extract_text()
        if extracted: 
            text += page.extract_text() + "\n"

with open("/Users/ferdouspathan/general_python_scripts/budget_2025.txt", "w", encoding="utf-8") as f: 
    f.write(text)

print(f"Done! Extracted {len(text.split())} words.")
