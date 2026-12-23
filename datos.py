import polars as pl
import random
from datetime import date, timedelta

def crear_ventas():
    random.seed(42)

    precios = {
        "Coca Cola": 2500,
        "Pan": 1200,
        "Leche": 1800,
        "Fideos": 1500,
        "Arroz": 2200,
        "Galletitas": 900
    }
    productos = list(precios.keys())
    ventas = []

    for i in range(100):
        producto = random.choice(productos)
        cantidad = random.randint(1,10)
        precio = precios[producto]

        ventas.append({
            "fecha": date(2026, 12, 20) - timedelta(days=random.randint(0, 30)),
            "producto": producto,
            "cantidad": cantidad,
            "precio": precio,
            "total": cantidad * precio
        })

    return pl.DataFrame(ventas)