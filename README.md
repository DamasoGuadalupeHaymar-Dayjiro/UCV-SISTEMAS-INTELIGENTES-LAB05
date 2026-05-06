````md
# UCV - Sistemas Inteligentes - Laboratorio 05

## Sistema de análisis estadístico de imágenes con FastAPI y OpenCV

Proyecto desarrollado para la **Guía de Práctica N.° 5** del curso **Sistemas Inteligentes**, enfocado en la construcción de una API REST para el análisis estadístico de imágenes utilizando FastAPI, OpenCV, NumPy y una arquitectura modular.

---

# 📘 Descripción del Proyecto

Este sistema permite la carga de imágenes a través de una API REST y realiza un análisis estadístico de sus píxeles, devolviendo métricas cuantitativas en formato JSON.

El procesamiento incluye:

- Recepción de imágenes mediante API
- Conversión a escala de grises con OpenCV
- Cálculo de métricas estadísticas
- Generación de resultados estructurados

---

# 🎯 Objetivo

Desarrollar una API capaz de analizar imágenes y generar métricas estadísticas básicas, integrando:

- FastAPI para la API REST
- OpenCV para procesamiento de imágenes
- NumPy para análisis estadístico
- Poetry para gestión del entorno
- Arquitectura modular de servicios

---

# 🛠 Tecnologías Utilizadas

- Python 3.12
- Poetry
- FastAPI
- Uvicorn
- OpenCV
- NumPy
- Matplotlib
- Pytest

---

# 📂 Estructura del Proyecto

```text
lab5_metrics/
│── pyproject.toml
│── poetry.lock
│── README.md
│── .gitignore
│── data/
│── src/
│   └── lab5_metrics/
│       ├── __init__.py
│       ├── analyzer.py
│       ├── visualize.py
│       ├── api/
│       │   ├── __init__.py
│       │   └── main.py
│       └── services/
│           ├── __init__.py
│           └── metrics_service.py
└── tests/
    └── test_metrics.py
````

---

# ⚙ Instalación del Proyecto

## 1. Clonar repositorio

```bash
git clone https://github.com/DamasoGuadalupeHaymar-Dayjiro/UCV-SISTEMAS-INTELIGENTES-LAB05.git
cd UCV-SISTEMAS-INTELIGENTES-LAB05
```

---

## 2. Instalar dependencias

```bash
poetry install
```

---

## 3. Activar entorno virtual

### Windows CMD:

```bash
.venv\Scripts\activate
```

### PowerShell:

```bash
.venv\Scripts\Activate.ps1
```

---

# ▶ Ejecución de la API

```bash
poetry run uvicorn lab5_metrics.api.main:app --reload
```

---

# 🌐 Documentación Interactiva (Swagger)

Una vez ejecutado:

```text
http://127.0.0.1:8000/docs
```

---

# 📌 Endpoints Disponibles

## GET /

Verifica que la API está funcionando correctamente.

### Respuesta:

```json
{
  "mensaje": "API de métricas de imágenes funcionando correctamente"
}
```

---

## POST /analyze-metrics

Permite subir una imagen para su análisis estadístico.

### Parámetro:

* file (imagen .jpg / .png)

### Respuesta:

```json
{
  "mensaje": "Análisis completado",
  "resultado": {
    "mean": 120.5,
    "std": 40.2,
    "min": 0,
    "max": 255
  }
}
```

---

# 🧠 Funcionamiento Interno

## Flujo del sistema:

1. Usuario envía imagen a la API
2. FastAPI recibe y almacena el archivo
3. OpenCV carga la imagen en escala de grises
4. NumPy calcula métricas estadísticas
5. Se devuelve respuesta en formato JSON

---

# 📷 Procesamiento de Imagen

## Archivo:

`src/lab5_metrics/services/metrics_service.py`

### Funcionalidades:

* Lectura de imagen
* Conversión a escala de grises
* Cálculo de métricas estadísticas
* Manejo de errores de carga

---

# 🧪 Pruebas

Ejecutar tests:

```bash
poetry run pytest
```

### Resultado esperado:

```text
1 passed
```

---

# 📊 Ejemplo de Código Principal

## analyzer.py

```python
import numpy as np

class ImageMetrics:
    def calcular_metricas(self, imagen):
        return {
            "mean": float(np.mean(imagen)),
            "std": float(np.std(imagen)),
            "min": int(np.min(imagen)),
            "max": int(np.max(imagen))
        }
```

---

# 📈 Visualización

Se genera un histograma de distribución de píxeles:

```python
plt.hist(imagen.flatten(), bins=50)
plt.title("Distribución de intensidad de píxeles")
plt.show()
```

---

# 📚 Aprendizajes Obtenidos

* Desarrollo de APIs con FastAPI
* Procesamiento de imágenes con OpenCV
* Análisis estadístico con NumPy
* Arquitectura modular de software
* Gestión profesional de proyectos con Poetry

---

# 🚀 Posibles Mejoras Futuras

* Implementar métricas avanzadas (entropía, contraste)
* Comparación entre múltiples imágenes
* Almacenamiento en base de datos
* Dashboard de visualización de métricas
* Integración con modelos de IA

---

# 👨‍💻 Autor

**Damaso Guadalupe Haymar Dayjiro**
Estudiante de Ingeniería de Sistemas
Universidad César Vallejo

---

# 📄 Curso

**Sistemas Inteligentes**
Guía de Práctica N.° 5
Sistema de análisis estadístico de imágenes

---

# 🏁 Estado del Proyecto

## ✅ Proyecto funcional y completado

* API REST implementada
* Análisis estadístico de imágenes
* Swagger habilitado
* Pruebas automatizadas
* Repositorio en GitHub configurado

```

