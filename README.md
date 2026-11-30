# Análisis de ventas de una tienda departamental con Python y MySQL

Proyecto final del curso **Procesamiento de Datos con Python** (Universidad Tecmilenio, Certificado de Ciencia de Datos).

Como Gerente de Sistemas de *Departamental del Norte*, una cadena ficticia con 12 sucursales en México, organicé y analicé las ventas de 2025 con dos objetivos: conocer las **tendencias de compra de los clientes** y detectar a los **proveedores que bajan sus precios** cuando sube la demanda.

> Los datos son **sintéticos**. Los generé con `generar_datos.py` (semilla fija), así que no contienen información real de clientes ni de empresas.

## Resultados principales

- Las preferencias de compra **dependen del género** (prueba Chi-cuadrada: χ² = 1158.33, p < 0.05). Las mujeres compran más Ropa Dama, Belleza y Hogar; los hombres, Electrónica, Ropa Caballero y Deportes.
- La **vectorización con NumPy** fue 26 veces más rápida que un ciclo `for`.
- La optimización de tipos de dato y la limpieza de nulos redujeron la memoria de **1.42 MB a 0.22 MB (~84%)**, con 97.3% de los registros conservados.
- Una **API con FastAPI** entrega un resumen en JSON y envía el reporte por correo (SMTP).
- Al unir las ventas con una base **MySQL**, todos los proveedores muestran una correlación negativa (de -0.81 a -0.90) entre demanda y costo. Calzado León Premium es el que más descuenta en temporada alta (9.6%).

## Contenido del proyecto

| Avance | Qué incluye |
| --- | --- |
| 1. Planteamiento | Ciclo `for` por campo llave (`id_cliente`) y diccionario de consultas |
| 2. Monitoreo | Recodificación con `.loc`, `apply` / `map` / `sorted` / `filter` con `lambda`, gráficas con Matplotlib, prueba Chi-cuadrada con SciPy |
| 3. Liberación de memoria | Vectorización con NumPy, reducción dimensional, limpieza de nulos (`dropna`, `fillna`), envío de correo y API con FastAPI |
| 4. Integración con MySQL | Conexión con `mysql-connector-python` y uniones `pd.merge` uno a uno, muchos a uno y muchos a muchos |

## Archivos

| Archivo | Descripción |
| --- | --- |
| `Proyecto_Final.ipynb` | Notebook con todo el análisis, resultados y conclusiones |
| `ventas_tienda.csv` | Base original: 6,000 ventas, 17 columnas, con nulos intencionales |
| `tienda_mysql.sql` | Script que crea la base MySQL `tienda_departamental` (5 tablas) |
| `generar_datos.py` | Script que genera los dos archivos de datos |
| `requirements.txt` | Librerías de Python necesarias |

## Cómo ejecutarlo

1. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```
2. Ejecuta `tienda_mysql.sql` en MySQL (por ejemplo, con MySQL Workbench).
3. Abre `Proyecto_Final.ipynb` en Jupyter y ejecuta las celdas en orden.
4. Para el envío de correo, cambia `tu_correo@gmail.com` por tu cuenta de Gmail y usa una [contraseña de aplicación](https://myaccount.google.com/apppasswords). Las contraseñas se piden con `getpass`, así que nunca quedan guardadas en el código.

## Tecnologías

Python · pandas · NumPy · SciPy · Matplotlib · FastAPI · uvicorn · MySQL · Jupyter
