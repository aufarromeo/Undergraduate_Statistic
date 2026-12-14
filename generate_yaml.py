import re

with open("book_structure_master.md", "r") as f:
    lines = f.readlines()

yaml_out = []
current_chapter = ""
current_folder = ""

in_target = False

for line in lines:
    line = line.strip()
    if line.startswith("## Part III - Advanced Modeling & Spatial"):
        in_target = True
        yaml_out.append("    # Part III - Advanced Modeling & Spatial")
        continue
    
    if not in_target:
        continue
        
    if line.startswith("## Part IV - Modern AI & Deep Learning"):
        yaml_out.append("\n    # Part IV - Modern AI & Deep Learning")
    elif line.startswith("### "):
        m = re.match(r"### (\d\d) (.*)", line)
        if m:
            num = m.group(1)
            name = m.group(2).split("*")[0].strip().lower()
            current_folder = f"{num}_{name}"
    elif line.startswith("- ") and "References" not in line:
        sub = line.split("- ")[1].split("*")[0].strip()
        if sub.endswith(".qmd"): sub = sub[:-4]
        
        if "_00_" in sub:
            yaml_out.append(f"    - part: {current_folder}/{sub}.qmd")
            yaml_out.append(f"      chapters:")
        else:
            yaml_out.append(f"        - {current_folder}/{sub}.qmd")

print("\n".join(yaml_out))
