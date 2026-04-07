import os
import json
import glob
from pypdf import PdfReader

def extraer_campos_pdf(ruta_pdf):
    reader = PdfReader(ruta_pdf)
    campos = reader.get_fields()
    
    if not campos:
        print(f"[{ruta_pdf}] El PDF no contiene campos interactivos (AcroForm).")
        return
        
    print(f"\nGenerando plantilla JSON para {ruta_pdf}...")
    
    plantilla_base = {}
    for clave, valor in campos.items():
        tipo = valor.get('/FT', 'Desconocido')
        # Si es un botón o casilla, inicializamos como False.
        # Si es un desplegable (/Ch) intentamos sacar la primera opción.
        # En caso contrario, usamos la propia clave como valor para el PDF de referencia.
        if tipo == '/Btn':
            plantilla_base[clave] = False
        elif tipo == '/Ch':
            opciones = valor.get('/Opt')
            if opciones and len(opciones) > 0:
                # pypdf a veces devuelve objetos en /Opt, usamos str() por si acaso o si son cadenas
                plantilla_base[clave] = str(opciones[0])
            else:
                plantilla_base[clave] = clave
        else:
            plantilla_base[clave] = clave
            
    # El diccionario principal que usa como clave el nombre del PDF destino a generar
    nombre_archivo_destino = os.path.basename(ruta_pdf).replace(".pdf", "_referencia.pdf")
    
    arquitectura_json = {
        nombre_archivo_destino: plantilla_base
    }
    
    # Nuevo nombre con sufijo "-plantilla" referenciando al pdf original
    nombre_base = os.path.splitext(os.path.basename(ruta_pdf))[0]
    nombre_json = f"{nombre_base}-plantilla.json"
            
    with open(nombre_json, "w", encoding="utf-8") as f:
        json.dump(arquitectura_json, f, indent=4, ensure_ascii=False)
        
    print(f"  -> Archivo '{nombre_json}' generado con éxito.")

def procesar_plantillas():
    # Obtener PDFs base de la carpeta (obviando los ya generados que contienen '_referencia')
    pdfs_base = [f for f in glob.glob("*.pdf") if "_referencia" not in f]
    
    if not pdfs_base:
        print("No se encontraron archivos PDF base.")
        return
        
    for pdf_base in pdfs_base:
        extraer_campos_pdf(pdf_base)

if __name__ == "__main__":
    procesar_plantillas()