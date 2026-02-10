# Apertus 8B con BentoML + vLLM

Despliegue del modelo **Apertus 8B Instruct** usando BentoML y vLLM para inferencia en GPU.

## Modelo

- **Nombre**: [swiss-ai/Apertus-8B-Instruct-2509](https://huggingface.co/swiss-ai/Apertus-8B-Instruct-2509)
- **Desarrollado por**: Swiss AI Initiative (EPFL, ETH Zurich, CSCS)
- **Parámetros**: 8B
- **Licencia**: Apache 2.0
- **Características**: Multilingüe (1000+ idiomas), contexto hasta 65K tokens

## Requisitos

- GPU NVIDIA con 24GB+ VRAM (probado en RTX 6000 Ada 48GB)
- Docker con NVIDIA Container Toolkit
- Python 3.11

## Uso rápido con Docker
```bash
docker run --gpus all -p 3000:3000 ghcr.io/acdonaire/apertus-vllm:v1.0
```

Accede a la API en: http://localhost:3000

## Desarrollo local
```bash
# Crear entorno
python3.11 -m venv venv
source venv/bin/activate

# Instalar dependencias
pip install bentoml vllm transformers huggingface_hub

# Ejecutar servicio
bentoml serve service:ApertusService
```

## API Endpoints

| Endpoint | Método | Descripción |
|----------|--------|-------------|
| `/generate` | POST | Genera texto a partir de un prompt |
| `/health` | POST | Verifica el estado del servicio |

### Ejemplo de uso
```bash
curl -X POST http://localhost:3000/generate \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Hola, ¿qué es la inteligencia artificial?", "max_tokens": 100}'
```

## Construcción
```bash
# Construir Bento
bentoml build

# Crear imagen Docker
bentoml containerize apertus_service:<tag> -t apertus-vllm:v1.0
```

## Proyecto

Desarrollado por [ColoqIALab](https://github.com/acdonaire) para pruebas de despliegue de modelos europeos open-source.
