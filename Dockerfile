FROM debian:bookworm-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

RUN apt-get update \
    && apt-get install -y --no-install-recommends python3 python3-tk xvfb xauth \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY tron.py tron_gui.py experimentos.py test_tron.py test_gui_smoke.py verifica_reducao_dirigida.py ./

RUN python3 -m unittest -v test_tron.py \
    && xvfb-run -a python3 test_gui_smoke.py \
    && python3 verifica_reducao_dirigida.py

CMD ["python3", "tron.py", "gui"]
