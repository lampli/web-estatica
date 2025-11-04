import os
import csv
import re
import shutil

CSV_FILE = "data/drive_images.csv" # el teu fitxer amb les columnes Any, Mes, Nom del fitxer, URL pública
HTML_DIR = "posts" # carpeta amb els fitxers HTML
BACKUP = True # crea còpia de seguretat abans de substituir

def carregar_urls(csv_path):
        mapping = {}
        with open(csv_path, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
        for row in reader:
            any_ = row["Any"].strip()
            mes = row["Mes"].strip().zfill(2)
            nom = row["Nom del fitxer"].strip()
            url = row["URL pública"].strip()

            # Rutes possibles
            local_path1 = f"./wp-content/uploads/{any_}/{mes}/{nom}"
            local_path2 = f"../wp-content/uploads/{any_}/{mes}/{nom}"
            local_path3 = f"../../wp-content/uploads/{any_}/{mes}/{nom}"

            mapping[local_path1] = url
            mapping[local_path2] = url
            mapping[local_path3] = url

        return mapping

def substituir_urls_html(html_path, mapping):
    with open(html_path, "r", encoding="utf-8") as f:
        content = f.read()

        modified = content
        replaced_count = 0

    for local_path, public_url in mapping.items():
        if local_path in modified:
            modified = modified.replace(local_path, public_url)
            replaced_count += 1

    if modified != content:
        if BACKUP:
            shutil.copy(html_path, html_path + ".bak")
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(modified)

    return replaced_count

def main():
    mapping = carregar_urls(CSV_FILE)
    print(f"✅ {len(mapping)} imatges carregades des de {CSV_FILE}")

    total_files = 0
    total_replacements = 0

    for root, _, files in os.walk(HTML_DIR):
        for filename in files:
            if filename.lower().endswith(".html"):
                html_path = os.path.join(root, filename)
                total_files += 1
                count = substituir_urls_html(html_path, mapping)
                total_replacements += count

                if count > 0:
                    print(f"🔁 {count} substitucions a {html_path}")

    print(f"\n📊 Processats {total_files} fitxers HTML amb {total_replacements} substitucions totals.")

    if name == "main":
        main()
