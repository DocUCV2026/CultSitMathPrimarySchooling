"""
Enriquece consolidado.csv con datos de consolidado_merged.csv.
Match por Title normalizado (consolidado.csv no tiene DOI).
Genera consolidado2.csv con todas las columnas de merged.
"""

import pandas as pd
import re
import unicodedata

# --- Lectura ---
df_base = pd.read_csv("consolidado.csv", sep=";", encoding="utf-8-sig", dtype=str)
df_merged = pd.read_csv("consolidado_merged.csv", sep=";", encoding="utf-8-sig", dtype=str)

print(f"consolidado.csv: {len(df_base)} registros, {len(df_base.columns)} columnas")
print(f"  Columnas: {list(df_base.columns)}")
print(f"consolidado_merged.csv: {len(df_merged)} registros, {len(df_merged.columns)} columnas")
print(f"  Columnas: {list(df_merged.columns)}")


# --- Normalización para matching ---
def normalize_title(title):
    if pd.isna(title) or str(title).strip() == "":
        return None
    t = str(title).strip().lower()
    # Quitar acentos
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode("ascii")
    # Solo alfanuméricos y espacios
    t = re.sub(r"[^a-z0-9\s]", "", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t


# --- Crear índice de búsqueda por título en merged ---
df_merged["_title_norm"] = df_merged["Title"].apply(normalize_title)

# Usar el registro de mayor Richness_Score si hay duplicados de título
df_merged["_richness_num"] = pd.to_numeric(df_merged["Richness_Score"], errors="coerce").fillna(0)
df_merged_sorted = df_merged.sort_values("_richness_num", ascending=False)

title_index = {}
for idx, row in df_merged_sorted.iterrows():
    t = row["_title_norm"]
    if t and t not in title_index:
        title_index[t] = idx

print(f"\nIndice titulo: {len(title_index)} entradas unicas en merged")

# --- Mapeo de campos existentes (base_col -> merged_col) ---
# Columnas que ya existen en consolidado.csv y se rellenan si estan vacias
field_map = {
    "Authors": "Authors",
    "Year": "Publication_Year",
    "Abstract": "Abstract",
}

# --- Campos nuevos: TODAS las columnas de merged que no existen en base ---
new_fields = [
    "Publication_Year",
    "Journal_Name",
    "Volume",
    "Issue",
    "Pages",
    "DOI",
    "Keywords",
    "Affiliations",
    "Publisher",
    "ISSN",
    "Language",
    "Document_Type",
    "URL",
    "Source_DB",
    "Merged_From",
    "Richness_Score",
    "Times_Cited",
    "Funding_Text",
    "Funding_Agency",
    "WoS_Accession",
    "WoS_Index",
    "Journal_ISO",
    "ERIC_ID",
]

# Filtrar solo los que realmente existen en merged y no en base
new_fields = [f for f in new_fields if f in df_merged.columns and f not in df_base.columns]

print(f"Campos existentes a rellenar: {list(field_map.keys())}")
print(f"Campos nuevos a agregar: {new_fields}")

# Inicializar nuevas columnas en base
for f in new_fields:
    df_base[f] = ""


# --- Funcion auxiliar ---
def is_empty(val):
    return pd.isna(val) or str(val).strip() == ""


# --- Matching y enriquecimiento ---
matched = 0
not_matched = 0
fields_filled = 0

for i, row in df_base.iterrows():
    title_norm = normalize_title(row.get("Title"))

    if title_norm and title_norm in title_index:
        merged_idx = title_index[title_norm]
        matched += 1
    else:
        not_matched += 1
        continue

    merged_row = df_merged.loc[merged_idx]

    # Llenar campos existentes vacios
    for base_col, merged_col in field_map.items():
        if base_col in df_base.columns and merged_col in df_merged.columns:
            if is_empty(row.get(base_col)) and not is_empty(merged_row.get(merged_col)):
                df_base.at[i, base_col] = merged_row[merged_col]
                fields_filled += 1

    # Agregar campos nuevos
    for f in new_fields:
        if is_empty(df_base.at[i, f]) and not is_empty(merged_row.get(f)):
            df_base.at[i, f] = merged_row[f]
            fields_filled += 1

# --- Reporte ---
total = len(df_base)
print(f"\n--- Resultados del enriquecimiento ---")
print(f"Total registros en consolidado: {total}")
print(f"Matched por titulo: {matched} ({matched/total*100:.1f}%)")
print(f"Sin match: {not_matched} ({not_matched/total*100:.1f}%)")
print(f"Campos rellenados: {fields_filled}")

# --- Guardar ---
df_base.to_csv("consolidado2.csv", sep=";", index=False, encoding="utf-8-sig")
print(f"\nArchivo generado: consolidado2.csv ({len(df_base)} registros, {len(df_base.columns)} columnas)")
print(f"  Columnas finales: {list(df_base.columns)}")

# --- Detalle de no matcheados ---
print(f"\n--- Articulos sin match ({not_matched}) ---")
for i, row in df_base.iterrows():
    title_norm = normalize_title(row.get("Title"))
    if not title_norm or title_norm not in title_index:
        print(f"  - [{row.get('Year','')}] {str(row.get('Title',''))[:100]}")
