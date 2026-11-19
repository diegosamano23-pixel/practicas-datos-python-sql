## Funcionamiento del programa 26_clima_config.py

- El programa funciona gracias al archivo 25_clima_api_main.py, el cual contiene la función para detecar el URL de la carpeta config_clima.json y consulte los datos del clima, fecha y el intervalo.
- El archivo 25 tiene la función main() dentro de ella que es donde se hace la validación de la URL y de los datos.
- El archivo 26 llama al main del archivo 25, y este main se ejecuta dentro del main dentro del archivo 26, esto para que muestre un error si no existe el archivo .json
- Cuando falta el archivo .json aparece el mensaje de Error "No se encontró el archivo .json"
- Cuando la URL está vacía aparece otro error: "No se proporcionó una URL"

- Se usa Python 3.14.5
- Para crear el entorno virtual ejecutar las siguientes líneas en la terminal integrada, no se requieren bibliotecas externas:
    -   Abre en VS Code la carpeta que contiene este README y usa su terminal integrada
    py -m venv .venv
    .\.venv\Scripts\python.exe --version
    .\.venv\Scripts\python.exe 26_clima_config.py
