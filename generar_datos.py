"""
Generador de datos sintéticos — Proyecto Final "Procesamiento de Datos con Python"
Caso: Tienda departamental "Departamental del Norte" con sucursales en todo el país.

Salidas:
  1. ventas_tienda.csv       -> Base de datos ORIGINAL (se trabaja en Python, Avances 1-3)
  2. tienda_mysql.sql        -> Base de datos MySQL complementaria (Avance 4: merges)
"""
import numpy as np
import pandas as pd
from datetime import date, timedelta

rng = np.random.default_rng(2026)  # semilla fija -> datos reproducibles

# ---------------------------------------------------------------- catálogos
ESTADOS = ["Nuevo León", "Jalisco", "Ciudad de México", "Estado de México", "Puebla",
           "Guanajuato", "Querétaro", "Yucatán", "Sonora", "Chihuahua",
           "Baja California", "Veracruz"]

SUCURSALES = [  # id, nombre, estado, ciudad
    (1, "Sucursal Monterrey Centro", "Nuevo León", "Monterrey"),
    (2, "Sucursal Guadalajara Andares", "Jalisco", "Zapopan"),
    (3, "Sucursal CDMX Polanco", "Ciudad de México", "Ciudad de México"),
    (4, "Sucursal Satélite", "Estado de México", "Naucalpan"),
    (5, "Sucursal Puebla Angelópolis", "Puebla", "Puebla"),
    (6, "Sucursal León", "Guanajuato", "León"),
    (7, "Sucursal Querétaro", "Querétaro", "Querétaro"),
    (8, "Sucursal Mérida", "Yucatán", "Mérida"),
    (9, "Sucursal Hermosillo", "Sonora", "Hermosillo"),
    (10, "Sucursal Chihuahua", "Chihuahua", "Chihuahua"),
    (11, "Sucursal Tijuana", "Baja California", "Tijuana"),
    (12, "Sucursal Veracruz", "Veracruz", "Boca del Río"),
]

# departamento -> lista de (producto, precio base MXN)
CATALOGO = {
    "Electrónica": [("Pantalla 55 pulgadas", 11999), ("Laptop 15 pulgadas", 15499),
                    ("Audífonos inalámbricos", 1899), ("Smartwatch", 3499),
                    ("Bocina Bluetooth", 1299), ("Tablet 10 pulgadas", 6499)],
    "Ropa Dama": [("Blusa casual", 499), ("Vestido de noche", 1499),
                  ("Jeans dama", 799), ("Chamarra dama", 1899), ("Bolsa de mano", 1199)],
    "Ropa Caballero": [("Camisa formal", 699), ("Jeans caballero", 899),
                       ("Traje completo", 4999), ("Chamarra caballero", 1999),
                       ("Playera deportiva", 399)],
    "Calzado": [("Tenis running", 1999), ("Zapato formal", 1599),
                ("Botas", 2299), ("Sandalias", 549)],
    "Hogar": [("Juego de sábanas", 899), ("Edredón matrimonial", 1499),
              ("Batería de cocina", 2499), ("Licuadora", 1199),
              ("Cafetera", 1399), ("Aspiradora", 3299)],
    "Belleza": [("Perfume dama", 1899), ("Loción caballero", 1699),
                ("Set de maquillaje", 999), ("Crema facial", 649)],
    "Deportes": [("Bicicleta de montaña", 6999), ("Caminadora", 12999),
                 ("Juego de mancuernas", 1499), ("Balón de fútbol americano", 599)],
    "Juguetería": [("Set de bloques", 899), ("Muñeca", 549),
                   ("Consola de videojuegos", 9999), ("Carro a control remoto", 1199)],
}

# Preferencia por género (peso relativo de compra por departamento)
PREF_GENERO = {
    "Femenino":  {"Electrónica": 0.9, "Ropa Dama": 2.6, "Ropa Caballero": 0.5, "Calzado": 1.3,
                  "Hogar": 1.7, "Belleza": 2.0, "Deportes": 0.7, "Juguetería": 1.1},
    "Masculino": {"Electrónica": 2.2, "Ropa Dama": 0.4, "Ropa Caballero": 2.0, "Calzado": 1.2,
                  "Hogar": 0.9, "Belleza": 0.8, "Deportes": 1.8, "Juguetería": 1.0},
}

PROVEEDORES = [  # id, nombre, departamento que surte, estado
    (1, "TecnoDistribuidora SA de CV", "Electrónica", "Nuevo León"),
    (2, "ElectroMayoreo del Bajío", "Electrónica", "Guanajuato"),
    (3, "Textiles Finos de México", "Ropa Dama", "Puebla"),
    (4, "Moda Express Distribución", "Ropa Dama", "Jalisco"),
    (5, "Confecciones del Norte", "Ropa Caballero", "Nuevo León"),
    (6, "Sastrería Industrial MX", "Ropa Caballero", "Estado de México"),
    (7, "Calzado León Premium", "Calzado", "Guanajuato"),
    (8, "Pies Ligeros Mayoreo", "Calzado", "Jalisco"),
    (9, "Casa y Cocina Distribuidores", "Hogar", "Ciudad de México"),
    (10, "Hogar Total Importaciones", "Hogar", "Baja California"),
    (11, "Cosméticos Selectos", "Belleza", "Ciudad de México"),
    (12, "Deportiva Nacional", "Deportes", "Querétaro"),
    (13, "Juguetes y Más Mayoreo", "Juguetería", "Estado de México"),
]

NOMBRES_F = ["María", "Guadalupe", "Ana", "Fernanda", "Sofía", "Valeria", "Daniela",
             "Lucía", "Andrea", "Ximena", "Paola", "Carmen", "Gabriela", "Regina", "Mariana"]
NOMBRES_M = ["José", "Juan", "Luis", "Carlos", "Miguel", "Jorge", "Eduardo", "Alejandro",
             "Diego", "Ricardo", "Fernando", "Roberto", "Santiago", "Emiliano", "Raúl"]
APELLIDOS = ["García", "Hernández", "Martínez", "López", "González", "Rodríguez", "Pérez",
             "Sánchez", "Ramírez", "Torres", "Flores", "Rivera", "Gómez", "Díaz", "Cruz",
             "Morales", "Reyes", "Ortiz", "Castillo", "Vargas"]
METODOS_PAGO = ["Tarjeta de crédito", "Tarjeta de débito", "Efectivo", "Monedero electrónico", "Transferencia"]

# ---------------------------------------------------------------- productos
productos = []
pid = 1
for depto, items in CATALOGO.items():
    provs = [p for p in PROVEEDORES if p[2] == depto]
    for nombre, precio in items:
        productos.append({"id_producto": pid, "producto": nombre, "departamento": depto,
                          "precio_lista": precio, "id_proveedor": provs[pid % len(provs)][0]})
        pid += 1
df_prod = pd.DataFrame(productos)

# ---------------------------------------------------------------- clientes
N_CLIENTES = 800
generos = rng.choice(["Femenino", "Masculino"], N_CLIENTES, p=[0.54, 0.46])
clientes = []
for i, g in enumerate(generos, start=1):
    nombre = rng.choice(NOMBRES_F if g == "Femenino" else NOMBRES_M)
    clientes.append({
        "id_cliente": 1000 + i,
        "nombre_cliente": f"{nombre} {rng.choice(APELLIDOS)} {rng.choice(APELLIDOS)}",
        "genero": g,
        "edad": int(np.clip(rng.normal(38, 12), 18, 80)),
        "id_sucursal": int(rng.integers(1, len(SUCURSALES) + 1)),
    })
df_cli = pd.DataFrame(clientes)
df_cli["estado"] = df_cli["id_sucursal"].map({s[0]: s[2] for s in SUCURSALES})

# ---------------------------------------------------------------- ventas (BD original)
N_VENTAS = 6000
inicio = date(2025, 1, 1)
dias = (date(2025, 12, 31) - inicio).days
# temporada: más ventas en noviembre (Buen Fin) y diciembre
pesos_dia = np.ones(dias + 1)
for d in range(dias + 1):
    m = (inicio + timedelta(d)).month
    pesos_dia[d] = {11: 1.8, 12: 2.3, 5: 1.3}.get(m, 1.0)
pesos_dia /= pesos_dia.sum()

ventas = []
for v in range(1, N_VENTAS + 1):
    c = df_cli.iloc[rng.integers(0, N_CLIENTES)]
    pref = PREF_GENERO[c["genero"]]
    deptos = list(pref.keys())
    w = np.array([pref[d] for d in deptos])
    # jóvenes compran más electrónica/deportes, mayores más hogar
    if c["edad"] < 30:
        w *= np.array([1.4, 1, 1, 1.1, 0.7, 1, 1.3, 0.8])
    elif c["edad"] > 50:
        w *= np.array([0.8, 1, 1, 0.9, 1.5, 1, 0.7, 1.3])
    depto = rng.choice(deptos, p=w / w.sum())
    p = df_prod[df_prod["departamento"] == depto].sample(1, random_state=int(rng.integers(1e9))).iloc[0]
    f = inicio + timedelta(int(rng.choice(dias + 1, p=pesos_dia)))
    descuento = 0.15 if f.month == 11 and 14 <= f.day <= 20 else (0.10 if f.month == 12 else 0.0)
    precio = round(p["precio_lista"] * (1 - descuento) * rng.uniform(0.97, 1.03), 2)
    cant = int(rng.choice([1, 1, 1, 1, 2, 2, 3]))
    # calificación (preferencia) 1-5 sesgada a la preferencia del género
    base = 3 + (pref[depto] - 1.2) * 0.8
    calif = int(np.clip(round(rng.normal(base, 0.9)), 1, 5))
    ventas.append({
        "id_venta": v,
        "fecha": f.isoformat(),
        "id_cliente": int(c["id_cliente"]),
        "nombre_cliente": c["nombre_cliente"],
        "genero": c["genero"],
        "edad": int(c["edad"]),
        "estado": c["estado"],
        "id_sucursal": int(c["id_sucursal"]),
        "id_producto": int(p["id_producto"]),
        "producto": p["producto"],
        "departamento": depto,
        "id_proveedor": int(p["id_proveedor"]),
        "precio_unitario": precio,
        "cantidad": cant,
        "total": round(precio * cant, 2),
        "metodo_pago": rng.choice(METODOS_PAGO, p=[0.38, 0.27, 0.18, 0.10, 0.07]),
        "calificacion": calif,
    })
df_v = pd.DataFrame(ventas).sort_values("fecha").reset_index(drop=True)
df_v["id_venta"] = range(1, len(df_v) + 1)

# ---------------------------------------------------------------- nulos (para Avance 3)
for col, frac in {"edad": 0.04, "metodo_pago": 0.03, "calificacion": 0.06,
                  "genero": 0.02, "estado": 0.02}.items():
    idx = rng.choice(df_v.index, int(len(df_v) * frac), replace=False)
    df_v.loc[idx, col] = np.nan
# Algunas filas casi vacías (registros corruptos del servidor)
idx = rng.choice(df_v.index, 40, replace=False)
df_v.loc[idx, ["nombre_cliente", "genero", "edad", "estado", "metodo_pago", "calificacion"]] = np.nan
df_v["edad"] = df_v["edad"].astype("Int64")
df_v["calificacion"] = df_v["calificacion"].astype("Int64")

df_v.to_csv("ventas_tienda.csv", index=False, encoding="utf-8-sig")

# ---------------------------------------------------------------- MySQL (Avance 4)
# Historial mensual de precios de proveedor: cuando sube la demanda de un producto,
# el proveedor ofrece descuento por volumen (baja su precio).
demanda = (df_v.assign(mes=pd.to_datetime(df_v["fecha"]).dt.month)
           .groupby(["id_producto", "mes"])["cantidad"].sum().unstack(fill_value=0))
hist = []
hid = 1
for _, p in df_prod.iterrows():
    # cada producto lo pueden surtir 2 proveedores del depto -> relación muchos a muchos
    provs = [pv[0] for pv in PROVEEDORES if pv[2] == p["departamento"]]
    for prov in provs:
        costo_base = p["precio_lista"] * rng.uniform(0.52, 0.62)
        dem = demanda.loc[p["id_producto"]] if p["id_producto"] in demanda.index else pd.Series(0, index=range(1, 13))
        dem_norm = (dem - dem.mean()) / (dem.std() + 1e-9)
        for mes in range(1, 13):
            factor = 1 - 0.04 * max(dem_norm.get(mes, 0), 0) + rng.normal(0, 0.01)
            hist.append((hid, prov, int(p["id_producto"]), f"2025-{mes:02d}-01",
                         round(costo_base * factor, 2)))
            hid += 1

GERENTES = ["Laura Treviño", "Óscar Villarreal", "Patricia Méndez", "Héctor Salinas",
            "Rocío Aguilar", "Arturo Navarro", "Claudia Ibarra", "Felipe Cervera",
            "Norma Valenzuela", "Ramón Quezada", "Silvia Ochoa", "Joaquín Lara"]

def q(s):
    return "'" + str(s).replace("'", "''") + "'"

lines = [
    "-- =============================================================",
    "-- Base de datos MySQL complementaria: tienda_departamental",
    "-- Proyecto Final - Procesamiento de Datos con Python (Avance 4)",
    "-- Relaciones para merge con ventas_tienda.csv:",
    "--   * sucursales  <-> gerentes_sucursal     : UNO A UNO",
    "--   * ventas (CSV) -> proveedores           : MUCHOS A UNO",
    "--   * productos   <-> proveedores (precios) : MUCHOS A MUCHOS",
    "-- =============================================================",
    "DROP DATABASE IF EXISTS tienda_departamental;",
    "CREATE DATABASE tienda_departamental CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;",
    "USE tienda_departamental;",
    "",
    "CREATE TABLE sucursales (\n  id_sucursal INT PRIMARY KEY,\n  nombre_sucursal VARCHAR(60) NOT NULL,\n"
    "  estado VARCHAR(40) NOT NULL,\n  ciudad VARCHAR(40) NOT NULL\n);",
    "",
    "CREATE TABLE gerentes_sucursal (\n  id_gerente INT PRIMARY KEY,\n  nombre_gerente VARCHAR(60) NOT NULL,\n"
    "  correo VARCHAR(80) NOT NULL,\n  id_sucursal INT NOT NULL UNIQUE,\n"
    "  FOREIGN KEY (id_sucursal) REFERENCES sucursales(id_sucursal)\n);",
    "",
    "CREATE TABLE proveedores (\n  id_proveedor INT PRIMARY KEY,\n  nombre_proveedor VARCHAR(60) NOT NULL,\n"
    "  departamento VARCHAR(30) NOT NULL,\n  estado VARCHAR(40) NOT NULL,\n  correo VARCHAR(80)\n);",
    "",
    "CREATE TABLE productos (\n  id_producto INT PRIMARY KEY,\n  producto VARCHAR(60) NOT NULL,\n"
    "  departamento VARCHAR(30) NOT NULL,\n  precio_lista DECIMAL(10,2) NOT NULL\n);",
    "",
    "CREATE TABLE precios_proveedor (\n  id_precio INT PRIMARY KEY,\n  id_proveedor INT NOT NULL,\n"
    "  id_producto INT NOT NULL,\n  mes DATE NOT NULL,\n  costo_unitario DECIMAL(10,2) NOT NULL,\n"
    "  FOREIGN KEY (id_proveedor) REFERENCES proveedores(id_proveedor),\n"
    "  FOREIGN KEY (id_producto) REFERENCES productos(id_producto)\n);",
    "",
]
lines.append("INSERT INTO sucursales VALUES\n" + ",\n".join(
    f"({s[0]}, {q(s[1])}, {q(s[2])}, {q(s[3])})" for s in SUCURSALES) + ";\n")
lines.append("INSERT INTO gerentes_sucursal VALUES\n" + ",\n".join(
    f"({100 + s[0]}, {q(g)}, {q(g.lower().replace(' ', '.').translate(str.maketrans('áéíóúñ', 'aeioun')) + '@departamentaldelnorte.mx')}, {s[0]})"
    for s, g in zip(SUCURSALES, GERENTES)) + ";\n")
lines.append("INSERT INTO proveedores VALUES\n" + ",\n".join(
    f"({p[0]}, {q(p[1])}, {q(p[2])}, {q(p[3])}, {q('ventas@proveedor' + str(p[0]) + '.mx')})"
    for p in PROVEEDORES) + ";\n")
lines.append("INSERT INTO productos VALUES\n" + ",\n".join(
    f"({r.id_producto}, {q(r.producto)}, {q(r.departamento)}, {r.precio_lista:.2f})"
    for r in df_prod.itertuples()) + ";\n")
for i in range(0, len(hist), 200):
    lines.append("INSERT INTO precios_proveedor VALUES\n" + ",\n".join(
        f"({h[0]}, {h[1]}, {h[2]}, {q(h[3])}, {h[4]:.2f})" for h in hist[i:i + 200]) + ";\n")

with open("tienda_mysql.sql", "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines))

print("ventas_tienda.csv:", df_v.shape)
print("Nulos por columna:\n", df_v.isna().sum()[df_v.isna().sum() > 0])
print("precios_proveedor filas:", len(hist), "| productos:", len(df_prod))
