# Week 4 - Automation practice
# Automation matlab ek hi kaam baar-baar haath se karne ki jagah
# Python se karwana. Yahan 2 chhote example hain.

import os
import shutil
from datetime import datetime


# Example 1: files ko unke type ke hisaab se folder me rakhna
def files_organise_karo(folder, dry_run=True):
    # dry_run=True matlab sirf print karega, asli me move nahi karega.
    # Pehle dry-run dekhna safe rehta hai.
    types = {
        ".jpg": "images", ".png": "images",
        ".pdf": "documents", ".txt": "documents",
        ".py": "code",
    }
    if not os.path.isdir(folder):
        print("Folder nahi mila:", folder)
        return
    for naam in os.listdir(folder):
        _, ext = os.path.splitext(naam)
        naya_folder = types.get(ext.lower(), "others")
        print(naam, "->", naya_folder)
        if not dry_run:
            target = os.path.join(folder, naya_folder)
            os.makedirs(target, exist_ok=True)
            shutil.move(os.path.join(folder, naam), os.path.join(target, naam))


# Example 2: aaj ki date ke saath ek chhoti report file banana
def daily_report_banao():
    aaj = datetime.now().strftime("%d-%m-%Y")
    file_naam = f"report_{aaj}.txt"
    with open(file_naam, "w") as f:
        f.write(f"Date: {aaj}\n")
        f.write("Aaj ka kaam: Week 4 APIs & Automation practice\n")
    print("Report ban gayi:", file_naam)


if __name__ == "__main__":
    print("=== Files organise (dry-run) ===")
    files_organise_karo(".")  # current folder, sirf print hoga
    print()
    print("=== Daily report ===")
    daily_report_banao()
