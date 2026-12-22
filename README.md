# S11 · Decisión (II): poner la lista en uso

**¿Qué tengo que entregar para que la recepción saque la lista sin mí?**

> **Proceso (CRISP-DM):**
>
> `1. Negocio` → `2. Diagnóstico` → `3. Preparación` → `4. Modelado` → `5. Evaluación` → **`6. Decisión`**
>
> **Método (5 casillas):**
>
> `Riesgo` → `Comprobación` → `Hallazgo` → `Decisión` → `Coste`

En la sesión 10 decidimos a quién llamar. Hoy esa lista tiene que salir **igual en un ordenador que no es el tuyo**.

- Las órdenes se copian en el terminal **de una en una**.
- **El copiloto, cerrado hasta la sección 4.**

| Fichero | Qué es |
|---|---|
| `lista.py` | El programa: una página que recibe las citas y devuelve la lista. Se arranca con `streamlit run lista.py` |
| `modelo.joblib` | El modelo ya entrenado |
| `requirements.txt` | Las librerías que usa el programa |
| `datos/citas.csv` | Las citas de hoy |
| `especificacion.md` | Lo que decides tú (sección 2) |
| `Dockerfile_por_auditar` | Una receta escrita para la clase (sección 3) |
| `auditoria_y_cierre.md` | Tu auditoría y tus respuestas (secciones 3 y 7) |

## 0.- Al llegar

1. Descarga `datos/citas.csv` a tu ordenador: clic derecho → *Download*.
2. Copia esta orden en el terminal. Descarga el Python que usaremos.

```bash
docker pull python:3.14-slim
```

## 1.- Probar en un ordenador limpio

**Riesgo:** que la lista solo salga en tu ordenador.

**Comprobación:** pedir `joblib`, la librería que abre el modelo, en un ordenador recién estrenado.

> **Cómo se lee `docker run --rm python:3.14-slim …`**
> - `docker run`: estrena un ordenador limpio.
> - `--rm`: al terminar, se tira.
> - `python:3.14-slim`: lo que trae puesto, Python 3.14 y poco más.
> - **El resto:** lo que hace dentro.

**Predice antes de cada una:** ¿dirá `Está` o dará error?

**Orden A.** Pide `joblib`:

```bash
docker run --rm python:3.14-slim python -c "import joblib; print('Está')"
```

**Orden B.** Lo instala y lo pide:

```bash
docker run --rm python:3.14-slim sh -c "pip install -q joblib 2>/dev/null; python -c \"import joblib; print('Está')\""
```

**Orden C.** Lo pide otra vez. Es la misma orden A:

```bash
docker run --rm python:3.14-slim python -c "import joblib; print('Está')"
```

**Tres palabras para lo que acaba de pasar:**

![Dockerfile, imagen y contenedor](caja.svg)

## 2.- Decidir qué entra en la imagen

**Riesgo:** pedirle al copiloto algo que no sabes describir.

Abre `especificacion.md` y contesta las cinco preguntas, **sin IA**.

## 3.- Leer y auditar un Dockerfile

Tus cinco respuestas se escriben así:

> **Ficha · las instrucciones de un Dockerfile**
> - `FROM`: de qué imagen parte. Con `:latest`, de la más reciente que haya ese día.
> - `WORKDIR`: en qué carpeta trabaja.
> - `COPY`: qué ficheros mete. `COPY . .` mete todos los de esta carpeta.
> - `RUN`: qué hace **al construir** la imagen; por ejemplo, instalar.
> - `CMD`: qué arranca **al poner en marcha** el contenedor.

Ahora abre `Dockerfile_por_auditar`. Se construye sin dar ningún error y, aun así, tiene **tres**. Apúntalos en `auditoria_y_cierre.md`, **sin IA**.

## 4.- Escribir el tuyo con el copiloto

Abre el copiloto y pega:

> «Escribe un Dockerfile que cumpla `especificacion.md`. No añadas nada que no esté ahí y explica cada línea en una frase.»

**Audítalo antes de guardarlo** como `Dockerfile`, sin extensión:

- ¿**Falta** alguna de tus cinco respuestas?
- ¿**Se repite** alguno de los tres errores?
- ¿**Sobra** algo?

> **Regla:** no firmes una línea que no sepas explicar.

Construye la imagen. `-t` le pone nombre y el punto final significa «con los ficheros de esta carpeta»:

```bash
docker build -t lista-llamadas .
```

## 5.- Comprobar que sale el mismo número

Pon en marcha el contenedor. Para pararlo, `Ctrl + C`.

```bash
docker run --rm -p 8501:8501 -e STREAMLIT_SERVER_ENABLE_CORS=false -e STREAMLIT_SERVER_ENABLE_XSRF_PROTECTION=false lista-llamadas
```

- `-p 8501:8501` abre el puerto por el que se entra a la página.
- Las dos opciones `-e` solo hacen falta porque trabajamos dentro de Codespaces.

**Comprobación 1.** Sube `citas.csv`: ¿sale el número de la sesión 10?

**Comprobación 2.** Que la use otra persona: panel *Ports* → clic derecho en `8501` → *Port Visibility* → *Public*. Pásale el enlace a un compañero.

**Comprobación 3.** Para el contenedor y mira qué hay dentro de la imagen. ¿Falta algo? ¿Hay algo que no debería estar?

```bash
docker run --rm lista-llamadas ls -R
```

## 6.- Cambiar el umbral

En la sesión 10, con una eficacia del `20 %`, el umbral pasaba a `0,30`. En `lista.py`, pon `UMBRAL = 0.30` y guarda.

**Predice** cuántas llamadas saldrán, y compruébalo:

1. Si repites **solo** la orden de la sección 5.
2. Si **construyes** otra vez (sección 4) y la repites.

## 7.- Cerrar, sin IA

Contesta la segunda parte de `auditoria_y_cierre.md`.

*Datos:* Medical Appointment No Shows (Kaggle, CC BY-NC-SA 4.0), adaptados para la clase.
