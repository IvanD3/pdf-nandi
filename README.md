# Generador Automático de Formularios PDF

Este conjunto de herramientas permite extraer los campos rellenables de una o varias plantillas PDF y generar múltiples archivos PDF con los datos inyectados de forma automática basándose en un archivo de datos (JSON).

## 🛠️ Requisitos e Instalación

Para ejecutar estos scripts se requiere tener instalado **Python 3** (se recomienda usar `python3.11`).

1. Abre una terminal y navega hasta la carpeta del proyecto.
2. Instala la dependencia obligatoria (`pypdf`) ejecutando:
   ```bash
   python3.11 -m pip install pypdf
   ```

---

## 🚀 Guía de Uso (Paso a Paso)

El flujo de trabajo se divide en dos fases: Extraer la estructura (molde) de tu PDF y posteriormente Rellenar los PDFs con los datos reales.

### PASO 1: Extraer plantilla de campos de un nuevo PDF
Si has añadido un PDF nuevo a la carpeta (por ejemplo, `Inspeccion.pdf`) y necesitas saber qué campos tiene para posteriormente rellenarlos por código:

1. Coloca el archivo original `.pdf` asegurándote de que no esté relleno.
2. Ejecuta el script analizador en tu terminal:
   ```bash
   python3.11 check-form.py
   ```
3. **Resultado:** Se generará un JSON de muestra llamado automáticamente `TuNombreDelPDF-plantilla.json` (por ejemplo, `Inspeccion-plantilla.json`). Este archivo guarda todos los campos existentes en el PDF listos para trabajar con ellos y usar de mapa.

---

### PASO 2: Preparar los datos reales para el PDF
A partir del mapa que hemos sacado en el paso 1, crearemos el documento final con tus datos.

1. **Localiza** el generador automático creado en el paso anterior (`-plantilla.json`).
2. **Copia y renombra** ese json para quitarle la etiqueta del final. El archivo debe llamarse casi igual que tu pdf.
   *Ejemplo: Copias `BoletinRBT-plantilla.json` y lo guardas como `BoletinRBT.json` o `boletinrbt.json`*
3. **Modifica el diccionario:** Abre tu nuevo archivo con un editor de texto. Cada clave principal puede dictar el nombre de un **nuevo archivo PDF**. 

   Ejemplo de cómo puede quedar para rellenar a dos clientes distintos de golpe (te generará 2 PDFs):
   ```json
   {
       "Cliente_JuanPerez.pdf": {
           "Textfield": "Juan Perez",
           "Localidad": "Madrid",
           "Casilla de verificación1": true
       },
       "Cliente_MariaLopez.pdf": {
           "Textfield": "Maria Lopez",
           "Localidad": "Barcelona",
           "Casilla de verificación1": false
       }
   }
   ```

---

### PASO 3: Ejecutar la generación masiva
Teniendo listos en la carpeta tu PDF base (ej. `BoletinRBT.pdf`) junto a su archivo con tus datos configurados (`BoletinRBT.json`):

1. Ejecuta el generador principal:
   ```bash
   python3.11 fill-pdfs.py
   ```
2. **Resultados reales:**
   * La herramienta detectará de inmediato los datos correspondientes.
   * Creará una carpeta en el directorio con el nombre de tu PDF (ej. carpeta `BoletinRBT/`).
   * En su interior depositará todos los PDFs correctamente rellenos y nombrados, listos para enviar a tus clientes u operarios.

---

## ℹ️ Aspectos Importantes a tener en Cuenta
* **Casillas de Marcación (Checkboxes) / Botones:** Para marcar una casilla en el `.json`, asigna el valor booleano en minúsculas sin comillas: `true`. Para dejarla vacía asigna `false`.
* **Desplegables (Opciones):** Los textos para listas cerradas que introduzcas en el `.json` deben existir literalmente como una opción dentro del PDF para que lo reconozca.
* **Warning de Firmas ("Signature forms not implemented yet"):** Si ves este mensaje en consola durante el paso 3, es seguro ignorarlo. Simplemente avisa que existen campos reservados para firmas criptográficas o manuales los cuales no permitimos alterar de forma automática para evitar corromper la validez del documento, por lo que se clonan dejándolos limpios.
* **Retroalimentación:** Para evitar duplicidades, el sistema se saltarás los PDFs que en el nombre contengan el texto `_referencia`.
