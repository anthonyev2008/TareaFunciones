def precio_total(precio_original, descuento_tienda):
    descuento = precio_original * (descuento_tienda / 100)
    precio_final = precio_original - descuento
    return precio_final
precio_articulo= 1500.0
descuento= 20.0
total_pagar = precio_total(precio_articulo, descuento)
print("---Resumen de su Compra---")
print(f"Precio original: ${precio_articulo}")
print(f"Descuento: {descuento}%")
print(f"Total a Pagar: ${total_pagar}")