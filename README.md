# DevEx ADK

¿Tienes una API lista y necesitas preparar el YAML de Kubernetes? Dile al agente cómo se llama, qué imagen usa y en qué puerto escucha.

La idea es que puedas preparar el manifiesto sin abrir un ticket. Gemini interpreta tu petición y una herramienta de Python valida los datos y aplica la [plantilla del equipo de plataforma](agents/devex/plantilla.py). Google ADK guarda el resultado en **Artifacts** para que puedas descargarlo y revisarlo.

El archivo incluye un `Deployment` y un `Service` interno de tipo `ClusterIP`. El agente no se conecta a tu clúster ni despliega la aplicación.

## Ejemplo de conversación

![El agente genera stock-api.yaml en ADK Web y actualiza el puerto de 8080 a 9090](docs/devex-demo.gif)

**Tú**

Prepara el YAML para mi API interna stock-api con imagen registry.example.com/stock-api:1.2.0 y puerto HTTP 8080.

**Agente**

El archivo `stock-api.yaml` ha sido generado correctamente y está listo para revisar en Artifacts. La URL interna prevista dentro del mismo namespace es `http://stock-api:8080`.

**Tú**

Corrijo un dato. Cambia solo el puerto a 9090.

**Agente**

He actualizado el archivo `stock-api.yaml` con el nuevo puerto. El archivo está listo para su revisión en Artifacts y la nueva URL interna prevista es `http://stock-api:9090`.

[Ver el YAML generado para el puerto 8080](examples/stock-api.yaml) · La imagen del ejemplo es ficticia.

## Cómo probarlo en local

Necesitas Python 3.10 o superior y una [clave de la API de Gemini](https://aistudio.google.com/apikey).

Desde la raíz del repositorio, crea un entorno virtual e instala las dependencias.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Crea el archivo `agents/devex/.env` y sustituye `tu_clave` por tu clave de Gemini.

```dotenv
GOOGLE_GENAI_USE_VERTEXAI=FALSE
GOOGLE_API_KEY=tu_clave
```

Arranca la interfaz de Google ADK.

```bash
adk web agents
```

Abre [ADK Web](http://127.0.0.1:8000/dev-ui/), selecciona `devex` y prueba el ejemplo. Para detener el servidor, pulsa `Ctrl+C` en la terminal.
