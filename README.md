# La lista de llamadas, en una caja

**Objetivo:** que otra persona obtenga la lista de la sesión 10 sin ti y sin instalar nada.

![Receta, imagen y contenedor](caja.svg)

| Fichero | Qué es |
|---|---|
| `lista.py` | El programa: una página que recibe las citas y devuelve la lista |
| `modelo.joblib` | El modelo ya entrenado |
| `requirements.txt` | Las librerías, con su versión exacta |
| `datos/citas.csv` | Las citas de hoy. **No viajan en la caja** |
| `especificacion.md` | Lo que decides tú, antes de pedir nada al copiloto |
| `Dockerfile_por_auditar` | Una receta con tres errores |

## Órdenes

Copia y pega en el terminal, **de una en una**.

**0. Al llegar:** descargar el Python que usará la caja

```bash
docker pull python:3.14-slim
```

**1. Un ordenador limpio.** Antes de cada una, predice qué saldrá.

```bash
docker run --rm python:3.14-slim python -c "import joblib; print('Está')"
```

```bash
docker run --rm python:3.14-slim sh -c "pip install -q joblib 2>/dev/null; python -c \"import joblib; print('Está')\""
```

```bash
docker run --rm python:3.14-slim python -c "import joblib; print('Está')"
```

**2. Construir la caja** (necesita tu `Dockerfile`)

```bash
docker build -t lista-llamadas .
```

**3. Ponerla en marcha.** Se abre en el navegador; para pararla, `Ctrl + C`.

```bash
docker run --rm -p 8501:8501 -e STREAMLIT_SERVER_ENABLE_CORS=false -e STREAMLIT_SERVER_ENABLE_XSRF_PROTECTION=false lista-llamadas
```

- `-p 8501:8501` abre la ventanilla por la que se entra a la página.
- Las dos opciones `-e` solo hacen falta porque trabajamos dentro de Codespaces.

**4. Mirar qué hay dentro**

```bash
docker run --rm lista-llamadas ls -R
```

**5. Cambiar el umbral.** En `lista.py`, pon `UMBRAL = 0.30` y guarda. Predice cuántas llamadas saldrán:

- si repites **solo la orden 3**;
- si repites **la 2 y después la 3**.

*Datos:* Medical Appointment No Shows (Kaggle, CC BY-NC-SA 4.0), adaptados para la clase.
