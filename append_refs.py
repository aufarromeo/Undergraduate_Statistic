import os

chapter_refs = {
    "01": """\n\n## References\n\n- General R and Python documentation.""",
    "02": """\n\n## References\n\n- Wasserman, L. *All of Statistics: A Concise Course in Statistical Inference*.""",
    "03": """\n\n## References\n\n- Kallenberg, O. *Foundations of Modern Probability*.""",
    "04": """\n\n## References\n\n- Rosidi. *Metode Numerik*.""",
    "05": """\n\n## References\n\n- Rencher, A. C., & Schaalje, G. B. *Linear Models in Statistics (Second Edition)*.""",
    "06": """\n\n## References\n\n- Montgomery, D. C. *Design and Analysis of Experiments*.""",
    "07": """\n\n## References\n\n- Cochran, W. G. *Sampling Techniques (Third Edition)*.\n- Scheaffer, R. L., Mendenhall III, W., Ott, R. L., & Gerow, K. *Elementary Survey Sampling (Seventh Edition)*.\n- Cowles, E. L., & Nelson, E. *An Introduction to Survey Research, Volume I*.\n- Latpate, R., Kshirsagar, J., Gupta, V. K., & Chandra, G. *Advanced Sampling Methods*.""",
    "08": """\n\n## References\n\n- Casella, G., & Berger, R. L. *Statistical Inference (Second Edition)*.\n- Hogg, R. V., McKean, J. W., & Craig, A. T. *Introduction to Mathematical Statistics, Eighth Edition*.\n- Ramachandran, K. M., & Tsokos, C. P. *Mathematical Statistics with Applications*."""
}

base_dir = r"c:\Users\ASUS\OneDrive - Institut Teknologi Sepuluh Nopember\Dokumen\002_Working\Book Project for my everything"

count = 0
for root, dirs, files in os.walk(base_dir):
    folder_name = os.path.basename(root)
    if len(folder_name) >= 2 and folder_name[:2].isdigit() and 1 <= int(folder_name[:2]) <= 8:
        ch_num = folder_name[:2]
        for f in files:
            if f.endswith(".qmd"):
                file_path = os.path.join(root, f)
                with open(file_path, "r", encoding="utf-8") as f_in:
                    content = f_in.read()
                
                if "## References" in content:
                    content = content[:content.find("## References")].rstrip()
                
                content += chapter_refs[ch_num] + "\n"
                
                with open(file_path, "w", encoding="utf-8") as f_out:
                    f_out.write(content)
                count += 1

# Process files in root directory
for f in os.listdir(base_dir):
    if f.endswith(".qmd") and len(f) >= 2 and f[:2].isdigit() and 1 <= int(f[:2]) <= 8:
        ch_num = f[:2]
        file_path = os.path.join(base_dir, f)
        if os.path.isfile(file_path):
            with open(file_path, "r", encoding="utf-8") as f_in:
                content = f_in.read()
            
            if "## References" in content:
                content = content[:content.find("## References")].rstrip()
            
            content += chapter_refs[ch_num] + "\n"
            
            with open(file_path, "w", encoding="utf-8") as f_out:
                f_out.write(content)
            count += 1

print(f"Finished updating {count} files.")
