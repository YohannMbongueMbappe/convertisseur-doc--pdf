import os
import subprocess

input_folder = "docs"
output_folder = "pdfs"

os.makedirs(output_folder, exist_ok=True)

for file in os.listdir(input_folder):
    if file.endswith(".doc"):
        input_path = os.path.abspath(os.path.join(input_folder, file))
        output_path = os.path.abspath(output_folder)

        print(f"Conversion de {file}...")

        subprocess.run([
            "soffice",
            "-env:UserInstallation=file:///tmp/libreoffice_conversion",
            "--headless",
            "--convert-to",
            "pdf:writer_pdf_Export",
            "--outdir",
            output_path,
            input_path
        ])

print(" Terminé.")
