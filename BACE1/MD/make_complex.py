import sys

if len(sys.argv) != 4:
    sys.exit("Usage: python merge_simple_named.py <protein.pdb> <ligand.pdb> <output.pdb>")

protein_in, ligand_in, output_pdb = sys.argv[1:]

def rename_ligand_resname(line, new_resname="LIG"):
    """Return the line with columns 18‑20 (residue name) replaced by new_resname."""
    if line.startswith(("ATOM  ", "HETATM")):
        line = f"{line[:17]}{new_resname:>3}{line[20:]}"
    return line

with open(protein_in) as prot, open(ligand_in) as lig, open(output_pdb, "w") as out:
    # header remarks
    out.write(f"REMARK  PROTEIN FILE: {protein_in}\n")
    out.write(f"REMARK  LIGAND  FILE: {ligand_in}\n")

    # copy protein (skip any original END)
    for line in prot:
        if not line.startswith("END"):
            out.write(line)

    # separator
    out.write("TER\n")

    # copy ligand, changing residue name to LIG
    for line in lig:
        if not line.startswith("END"):
            out.write(rename_ligand_resname(line))

    # final END
    out.write("END\n")

print(f"Merged file written to {output_pdb}")