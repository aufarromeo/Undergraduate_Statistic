import os
import glob

workspace = r"c:\Users\ASUS\OneDrive - Institut Teknologi Sepuluh Nopember\Dokumen\002_Working\Book Project for my everything"

qmd_files = glob.glob(os.path.join(workspace, "**", "*.qmd"), recursive=True)

report = []
for fpath in qmd_files:
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if "## References" in content:
        ref_section = content.split("## References")[-1].strip()
        report.append(f"=== {os.path.relpath(fpath, workspace)} ===\n{ref_section}\n")

with open(os.path.join(workspace, "ref_check.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(report))
