# 📋 Futuras Mejoras (TODO)

Este documento es un brainstorming de ideas para llevar la herramienta de rellenado de PDFs al siguiente nivel, especialmente de cara a facilitar el uso al usuario final y automatizar procesos más complejos.

## 💾 Integración de Datos
- [ ] **Soporte para Excel / CSV**: Actualmente depende de JSON, que no siempre es amigable para los operarios. Leer y mapear filas directamente desde un archivo `.csv` o `.xlsx` (donde cada columna sea el nombre del campo y cada fila un cliente/PDF) agilizaría el trabajo enormemente.
- [ ] **Obtención desde una API Base de Datos**: Añadir lógica para que `fill-pdfs.py` obtenga sus configuraciones y valores desde un endpoint API o base de datos en lugar de un archivo en texto plano.
- [ ] **Validación y Análisis de Opciones (`/Opt`)**: Que al generar la plantilla JSON, en lugar de preseleccionar el primer valor válido, se provea una lista visual al operario (por ejemplo en un README anexo o metadatos) de cuáles son los valores exactos exactos permitidos para los campos `/Ch` (desplegables).

## 🔒 Formato y Exportación del PDF
- [ ] **Acoplamiento (Flatten PDF)**: Al guardar el PDF relleno, "planchar" o aplastar los campos (convertir de AcroForm a texto base vectorizado) para deshabilitar su edición posterior y evitar que el cliente final pueda cambiar los valores del PDF que se le envía.
- [ ] **Unificación de PDFs (Merge)**: Un flag opcional en el script para que devuelva un único archivo grande `.pdf` que contenga todos los PDF generados de esa base en páginas consecutivas, facilitando la impresión masiva.
- [ ] **Inclusión de Imágenes (Firmas y Sellos)**: Añadir compatibilidad para leer y superponer una imagen (como una firma o un sello oficial) en coordenadas específicas del PDF o en relación a un campo.

## 🖥️ Interfaz y Usabilidad (GUI)
- [ ] **Panel Interfaz (Dashboard / Web)**: Migrar el flujo actual por terminal a una interfaz mínima y local (por ejemplo con `Tkinter`, `PySide`, o un servidor rápido en `Streamlit`/`FastAPI`) donde el usuario simplemente arrastre el PDF, arrastre el JSON o CSV, y vea los PDF completados.
- [ ] **Validación de Integridad Mínima**: Antes de generar los archivos, que el script analice el JSON buscando si se le han pasado campos con errores tipográficos basándose en la plantilla, para advertir al operario de "*El campo 'Nommbre' no existe en el PDF*".
- [ ] **Logs y Archivo de Errores (`.log`)**: Implementar guardado de auditorías en la carpeta objetivo detallando qué ha rellenado bien, cuántos PDF se han generado y con qué fecha y hora por si saltan fallos tras automatizaciones nocturnas.
