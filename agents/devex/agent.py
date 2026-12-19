import os

from google.adk.agents import LlmAgent
from google.adk.tools import ToolContext
from google.genai import types

from .plantilla import generar_manifiesto


async def preparar_api(nombre: str, imagen: str, puerto: int, tool_context: ToolContext) -> dict:
    """Prepara el YAML de una API interna a partir del nombre, la imagen con versión y el puerto HTTP."""
    try:
        yaml = generar_manifiesto(nombre, imagen, puerto)
    except ValueError as error:
        return {"error": str(error)}

    archivo = f"{nombre}.yaml"
    contenido = types.Part.from_bytes(data=yaml.encode(), mime_type="text/yaml")
    version = await tool_context.save_artifact(filename=archivo, artifact=contenido)
    return {"archivo": archivo, "version": version, "servicio_interno": f"http://{nombre}:{puerto}"}


root_agent = LlmAgent(
    name="devex",
    model=os.getenv("GEMINI_MODEL", "gemini-3.1-flash-lite"),
    instruction="""Ayudas a preparar APIs HTTP internas para Kubernetes en desarrollo.
Responde brevemente en español. Pide solo los datos que falten: nombre de la API,
imagen con etiqueta de versión y puerto HTTP. Usa preparar_api para generar el YAML.
Si cambia un dato, conserva los demás y vuelve a usar la herramienta.
Si hay un error, pide la corrección. Si funciona, indica el archivo en Artifacts
y la URL interna prevista en el mismo namespace. El archivo está listo para revisar.
No has desplegado nada ni tienes acceso al clúster.""",
    tools=[preparar_api],
)
