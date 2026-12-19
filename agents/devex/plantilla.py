import re


def generar_manifiesto(nombre: str, imagen: str, puerto: int) -> str:
    if len(nombre) > 63 or not re.fullmatch(r"[a-z](?:[a-z0-9-]*[a-z0-9])?", nombre):
        raise ValueError("Usa un nombre de hasta 63 caracteres, como stock-api.")
    formato = r"[a-z0-9]+(?:[._/-][a-z0-9]+)*:\w[\w.-]{0,127}"
    if not re.fullmatch(formato, imagen, re.ASCII) or imagen.endswith(":latest"):
        raise ValueError("Indica una imagen con versión explícita, como registry.example.com/stock-api:1.2.0.")
    if type(puerto) is not int or not 1 <= puerto <= 65535:
        raise ValueError("El puerto debe ser un entero entre 1 y 65535.")

    return f"""apiVersion: apps/v1
kind: Deployment
metadata:
  name: "{nombre}"
spec:
  replicas: 1
  selector:
    matchLabels:
      app: "{nombre}"
  template:
    metadata:
      labels:
        app: "{nombre}"
    spec:
      automountServiceAccountToken: false
      containers:
        - name: "{nombre}"
          image: "{imagen}"
          ports:
            - name: http
              containerPort: {puerto}
          readinessProbe:
            tcpSocket:
              port: http
          resources:
            requests:
              cpu: 100m
              memory: 128Mi
---
apiVersion: v1
kind: Service
metadata:
  name: "{nombre}"
spec:
  type: ClusterIP
  selector:
    app: "{nombre}"
  ports:
    - port: {puerto}
      targetPort: http
"""
