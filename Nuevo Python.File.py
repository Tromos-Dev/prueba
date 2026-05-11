def crear_documentacion():
    # Definimos los nombres de los archivos
    archivo_ignore = ".gitignore"
    archivo_readme = "README.md"

    # Texto que ira dentro del .gitignore
    # El asterisco (*) es un comodin que significa "cualquier cosa"
    contenido_ignore = "__pycache__/\n*.pyc\n.vscode/"

    # Texto para el README usando formato Markdown
    contenido_readme = "# Mi Primer Repositorio\n\nProyecto de prueba de **Tromos-Dev**."

    # 'with' asegura que el archivo se cierre solo al terminar
    # 'open' busca el archivo; 'w' significa 'Write' (Escribir/Sobrescribir)
    with open(archivo_ignore, "w") as f1:
        f1.write(contenido_ignore)

    with open(archivo_readme, "w") as f2:
        f2.write(contenido_readme)

    print("Archivos creados con exito.")

if __name__ == "__main__":
    crear_documentacion()

## este es un comentario solo para probar 
