import pdfplumber
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

pdf_path = r"D:\star\document\尖叫戈壁场景修改方案.pdf"
output_path = r"D:\star\document\尖叫戈壁场景修改方案.md"

all_text = []

with pdfplumber.open(pdf_path) as pdf:
    all_text.append(f"# 尖叫戈壁场景修改方案\n")
    all_text.append(f"**总页数**: {len(pdf.pages)}\n")
    
    for i, page in enumerate(pdf.pages):
        text = page.extract_text()
        all_text.append(f"\n## 第{i+1}页\n")
        if text:
            all_text.append(text)
        else:
            all_text.append("*(此页无可提取文字，可能为纯图片)*")

with open(output_path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(all_text))

print(f"Done! Extracted {len(pdf.pages)} pages to: {output_path}")
