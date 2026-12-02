def saludar(nombre: str) → str:
return f"¡Hola, {Nombre}! Bienvenido al proyecto colaborativo con Git y Github."
if __name__ == "__main__":
    usuario = input ("Ingresa tu nombre: ").strip () or "Nahomy"
    print(saludar(usuario)) 