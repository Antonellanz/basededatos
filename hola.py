import pandas as pd

# 1. Base inicial en memoria
datos_licitaciones = [
    {"hospital": "Hospital Córdoba", "producto": "Omeprazol 20 MG", "nuestro_precio": 33.48, "estado": "Ganado"},
    {"hospital": "Hospital de Niños", "producto": "Atorvastatina 20", "nuestro_precio": 936.00, "estado": "Perdido"},
    {"hospital": "Hospital Misericordia", "producto": "Clonazepam 1 MG", "nuestro_precio": 29.70, "estado": "Ganado"},
    {"hospital": "Hospital Córdoba", "producto": "Amlodipina 10 MG", "nuestro_precio": 55.98, "estado": "Perdido"},
    {"hospital": "Maternidad Provincial", "producto": "Vaso Descartable x 100", "nuestro_precio": 38.33, "estado": "Ganado"},
    {"hospital": "Hospital Dr. Rawson", "producto": "Limas de Endodoncia", "nuestro_precio": 9614.00, "estado": "Perdido"}
]

df = pd.DataFrame(datos_licitaciones)

# 2. PROCESO DE EXPORTACIÓN (Guardar a disco)
df.to_csv("historial_licitaciones.csv", index=False)
print("💾 ¡Éxito! Archivo 'historial_licitaciones.csv' creado físicamente.")

# 3. Simulación: Borramos la variable original de la memoria RAM
del df 

# 4. PROCESO DE IMPORTACIÓN (Leer desde disco)
# Imaginá que este es un script nuevo que corre mañana a la mañana
df_importado = pd.read_csv("historial_licitaciones.csv")

print("\n📂 --- TABLA LEÍDA DESDE EL ARCHIVO CSV EXTERNO ---")
print(df_importado)

# 5. Volvemos a aplicar el filtro que aprendiste en el bloque anterior para chequear que funcione igual
df_ganados = df_importado[df_importado["estado"] == "Ganado"]
print("\n🏆 --- FILTRO SOBRE LA DATA IMPORTADA (SOLO GANADOS) ---")
print(df_ganados)