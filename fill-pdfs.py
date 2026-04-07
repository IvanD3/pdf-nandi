import os
import json
import glob
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, BooleanObject

def procesar_archivos():
    # 1. Obtener PDFs de la carpeta (obviamos los '_referencia' o ya generados si los hubiera)
    pdfs_base = [f for f in glob.glob("*.pdf") if "_referencia" not in f]
    
    for pdf_base in pdfs_base:
        nombre_base = os.path.splitext(pdf_base)[0] # Ej: BoletinRBT
        
        # Buscar el JSON asociado. Verificamos el mismo nombre exacto o en minúsculas.
        posibles_jsons = [f"{nombre_base}.json", f"{nombre_base.lower()}.json"]
        archivo_json = None
        for pj in posibles_jsons:
            if os.path.exists(pj):
                archivo_json = pj
                break
                
        if not archivo_json:
            print(f"[{pdf_base}] Omitiendo. No se ha encontrado su JSON ({nombre_base}.json o similar).")
            continue
            
        print(f"\nProcesando el documento base: {pdf_base} y su diccionario: {archivo_json}")
        
        # 2. Crear una carpeta con el mismo nombre (ej. carpeta "BoletinRBT")
        carpeta_destino = nombre_base
        os.makedirs(carpeta_destino, exist_ok=True)
        
        # 3. Iterar el JSON
        with open(archivo_json, "r", encoding="utf-8") as f:
            diccionario_plantillas = json.load(f)
            
        # 4. Iterar cada clave (nombre del pdf) y su contenido (diccionario a rellenar)
        for nombre_pdf_generado, campos_a_rellenar in diccionario_plantillas.items():
            
            reader = PdfReader(pdf_base)
            writer = PdfWriter()
            
            # Agregamos las páginas del base al escritor
            writer.append(reader)
            
            # Actualizamos los campos con los valores preestablecidos
            for page in writer.pages:
                writer.update_page_form_field_values(page, campos_a_rellenar)
                
            # Truco para que Acrobat y visores de Apple muestren los campos completados
            if "/AcroForm" in writer.root_object:
                writer.root_object["/AcroForm"][NameObject("/NeedAppearances")] = BooleanObject(True)
                
            # Construimos la ruta de salida dentro de su nueva carpeta
            ruta_generada = os.path.join(carpeta_destino, nombre_pdf_generado)
            
            # Escribir y generar el PDF final
            with open(ruta_generada, "wb") as pdf_salida:
                writer.write(pdf_salida)
                
            print(f"  -> {nombre_pdf_generado} generado correctamente con {len(campos_a_rellenar)} campos rellenados.")

if __name__ == "__main__":
    procesar_archivos()
