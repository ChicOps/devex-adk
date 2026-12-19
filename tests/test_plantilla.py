import unittest

import yaml

from agents.devex.plantilla import generar_manifiesto

IMAGEN = "registry.example.com/stock-api:1.2.0"


class TestPlantilla(unittest.TestCase):
    def test_servicio_interno(self):
        contenido = generar_manifiesto("stock-api", IMAGEN, 8080)
        deployment, servicio = yaml.safe_load_all(contenido)
        pod = deployment["spec"]["template"]
        contenedor = pod["spec"]["containers"][0]
        self.assertEqual(contenedor["image"], IMAGEN)
        self.assertEqual(servicio["spec"]["type"], "ClusterIP")
        self.assertEqual(servicio["spec"]["selector"], pod["metadata"]["labels"])
        puerto = servicio["spec"]["ports"][0]
        self.assertEqual(puerto["port"], 8080)
        self.assertEqual(puerto["targetPort"], contenedor["ports"][0]["name"])
        self.assertEqual(contenedor["ports"][0]["containerPort"], 8080)

    def test_entradas_invalidas(self):
        for datos in [
            ("stock_api", IMAGEN, 8080),
            ("stock-api", "stock:latest", 8080),
            ("stock-api", "stock", 8080),
            ("stock-api", IMAGEN, 0),
            ("stock-api", IMAGEN, 65536),
        ]:
            with self.subTest(datos=datos), self.assertRaises(ValueError):
                generar_manifiesto(*datos)
