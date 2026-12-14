import os
import json
from pypdf import PdfReader

# Offset dictionary: printed page number to physical page number offset (physical - printed)
offsets = {
    "all-of-statistics.pdf": 14,
    "Foundations of Modern Probability - Olav Kallenberg.pdf": 8,
    "mathematics of machine learning.pdf": 12,
    "LinearModelsInStatistics.pdf": 12,
    "E-book_SamplingTechniques by Cochran.pdf": 20,
    "George-Casella--Roger-L.-Berger---Statistical-Inference-Cengage-Learning--2001-.pdf": 18,
    "8th Introduction to mathematical statistics Robert V. Hogg, Joseph W. McKean, Allen Thornton Craig 8 edition.pdf": 14
}

workspace = r"c:\Users\ASUS\OneDrive - Institut Teknologi Sepuluh Nopember\Dokumen\002_Working\Book Project for my everything"
mappings_file = os.path.join(workspace, "part1_mappings.json")
book_dir = os.path.join(workspace, "Book")
output_dir = os.path.join(workspace, "temp_extracted_text")

os.makedirs(output_dir, exist_ok=True)

with open(mappings_file, "r", encoding="utf-8") as f:
    mappings = json.load(f)

for ch_code, ch_info in mappings.items():
    print(f"Processing Chapter {ch_code}: {ch_info['title']}...")
    for sub_code, sub_info in ch_info["subchapters"].items():
        book_name = sub_info["book"]
        if book_name == "General Documentation":
            # Create a placeholder file for general documentation
            placeholder_path = os.path.join(output_dir, f"{sub_code}.txt")
            with open(placeholder_path, "w", encoding="utf-8") as out_f:
                out_f.write(f"General documentation and knowledge for {sub_code}.\nKeywords: {', '.join(sub_info['topics'])}")
            continue

        pdf_path = os.path.join(book_dir, book_name)
        if not os.path.exists(pdf_path):
            print(f"Warning: PDF not found: {pdf_path}")
            continue

        start_page, end_page = sub_info["pages"]
        offset = offsets.get(book_name, 0)
        
        # Apply offset and buffer (2 pages before and after)
        phys_start = max(0, start_page + offset - 2)
        phys_end = end_page + offset + 2

        print(f"  Extracting {sub_code} from {book_name} (printed pages {start_page}-{end_page}, physical pages {phys_start}-{phys_end})...")

        try:
            reader = PdfReader(pdf_path)
            total_phys_pages = len(reader.pages)
            phys_end = min(total_phys_pages, phys_end)
            
            extracted_text = []
            for p_num in range(phys_start, phys_end):
                page_text = reader.pages[p_num].extract_text()
                extracted_text.append(f"--- Physical Page {p_num + 1} (Printed Page {p_num + 1 - offset}) ---\n{page_text}\n")

            output_path = os.path.join(output_dir, f"{sub_code}.txt")
            with open(output_path, "w", encoding="utf-8") as out_f:
                out_f.write("".join(extracted_text))
            print(f"    Saved to {output_path}")
        except Exception as e:
            print(f"    Error reading PDF {pdf_path}: {e}")

print("Extraction completed.")
