import os
import subprocess

# === Configuration ===
vina_path = r"C:\Users\poula\Documents\The Scripps Research Institute\Vina\vina.exe"
receptor = "2wjoclean.pdbqt"

# === Grid box coordinates for BACE1 ===
center_x = 26.593
center_y = 41.585
center_z = 41.026
size_x = 60.0
size_y = 60.0
size_z = 60.0

# === Output directory ===
output_dir = "vina_outputs_bace1"
os.makedirs(output_dir, exist_ok=True)

# === Dock each ligand ===
ligands = [
    "TND.pdbqt", "TND-1.pdbqt", "TND-2.pdbqt", "TND-3.pdbqt", "TND-4.pdbqt",
    "TND-5.pdbqt", "TND-6.pdbqt", "TND-7.pdbqt", "TND-8.pdbqt", "TND-9.pdbqt",
    "TND-10.pdbqt", "TND-11.pdbqt", "TND-12.pdbqt", "TND-13.pdbqt", "TND-14.pdbqt", "TND-15.pdbqt"
]

for ligand in ligands:
    name = ligand.split(".")[0]
    out_pdbqt = os.path.join(output_dir, f"{name}_out.pdbqt")
    log_file = os.path.join(output_dir, f"{name}_log.txt")

    command = [
        vina_path,
        "--receptor", receptor,
        "--ligand", ligand,
        "--center_x", str(center_x),
        "--center_y", str(center_y),
        "--center_z", str(center_z),
        "--size_x", str(size_x),
        "--size_y", str(size_y),
        "--size_z", str(size_z),
        "--out", out_pdbqt,
        "--log", log_file,
        "--exhaustiveness", "16"
    ]

    print(f"\n⏳ Docking {ligand}...")
    subprocess.run(command)

print("\n✅ Docking completed for all ligands.")
