import pandas as pd

EXCEL="flux.xlsx"
OUT_APPS="../model/applications.dsl"
OUT_FLOWS="../model/flows.dsl"

df=pd.read_excel(EXCEL)

apps=set(df['source_app']).union(df['target_app'])

with open(OUT_APPS,"w") as f:
    f.write('!include ../meta.dsl\n\nmodel {\n')
    for a in sorted(apps):
        f.write(f'    @system {a} "{a}" "" ""\n')
    f.write('}\n')

with open(OUT_FLOWS,"w") as f:
    f.write('!include ../meta.dsl\n\nmodel {\n')
    for _,r in df.iterrows():
        lbl=f"{r['flux_type']} {r['protocole']} {r['endpoint']} - {r['description']}"
        f.write(f'    @rel {r["source_app"]} {r["target_app"]} "{lbl}" "{r["flux_type"]}"\n')
    f.write('}\n')

print("DSL généré.")