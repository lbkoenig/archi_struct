# import pandas as pd

# EXCEL="flux.xlsx"
# OUT_APPS="../model/applications.dsl"
# OUT_FLOWS="../model/flows.dsl"

# df=pd.read_excel(EXCEL)

# apps=set(df['source_app']).union(df['target_app'])

# with open(OUT_APPS,"w") as f:
#     f.write('!include ../meta.dsl\n\nmodel {\n')
#     for a in sorted(apps):
#         f.write(f'    @system {a} "{a}" "" ""\n')
#     f.write('}\n')

# with open(OUT_FLOWS,"w") as f:
#     f.write('!include ../meta.dsl\n\nmodel {\n')
#     for _,r in df.iterrows():
#         lbl=f"{r['flux_type']} {r['protocole']} {r['endpoint']} - {r['description']}"
#         f.write(f'    @rel {r["source_app"]} {r["target_app"]} "{lbl}" "{r["flux_type"]}"\n')
#     f.write('}\n')

# print("DSL généré.")

import pandas as pd

EXCEL = "applications.xlsx"

OUT_APPS = "model/applications.dsl"
OUT_FLOWS = "model/flows.dsl"

def parse_list(cell):
    """Transforme une cellule liste 'A,B,C' en liste ['A','B','C']"""
    if pd.isna(cell):
        return []
    return [x.strip() for x in str(cell).split(",") if x.strip()]

# Lecture
df = pd.read_excel(EXCEL)

# ---------------------------------------------------------------------
# Génération du fichier applications.dsl
# ---------------------------------------------------------------------
with open(OUT_APPS, "w", encoding="utf-8") as f:
    f.write('!include ../meta.dsl\n\n')
    f.write('model {\n')
    for _, row in df.iterrows():
        app = row["application_name"]
        desc = row.get("description", "")
        f.write(f'    @system {app} "{app}" "{desc}" ""\n')
    f.write('}\n')

# ---------------------------------------------------------------------
# Génération du fichier flows.dsl
# ---------------------------------------------------------------------
with open(OUT_FLOWS, "w", encoding="utf-8") as f:
    f.write('!include ../meta.dsl\n\n')
    f.write('model {\n')

    for _, row in df.iterrows():
        app = row["application_name"]

        # 1. clt_app = appels sortants
        clt = parse_list(row.get("clt_app", ""))
        for target in clt:
            f.write(f'    @rel {app} {target} "Appel sortant" "CALL"\n')

        # 2. provider_app = consommateurs
        providers = parse_list(row.get("provider_app", ""))
        for caller in providers:
            f.write(f'    @rel {caller} {app} "Appel entrant" "CALL"\n')

    f.write('}\n')

print("Fichiers DSL générés :")
print(f" - {OUT_APPS}")
print(f" - {OUT_FLOWS}")
