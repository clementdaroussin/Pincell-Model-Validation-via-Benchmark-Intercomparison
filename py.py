import os

path_xml = os.environ.get('OPENMC_CROSS_SECTIONS')
print(f"--- ANALYSE DIRECTE DU FICHIER : {path_xml} ---")

with open(path_xml, 'r') as f:
    lines = f.readlines()

thermal_found = False
for i, line in enumerate(lines):
    if 'type="thermal"' in line or "type='thermal'" in line:
        # On cherche l'attribut 'materials' ou 'name' dans cette ligne
        print(f"Ligne trouvée : {line.strip()}")
        thermal_found = True

if not thermal_found:
    print("\nERREUR CRITIQUE : Aucune table thermique n'est déclarée dans ton XML.")
    print("Ton dossier /home/clem/openmc/nuclear_datas/jeff-3.3-hdf5/ contient-il des fichiers finissant par .h5 avec 'thermal' dans le nom ?")