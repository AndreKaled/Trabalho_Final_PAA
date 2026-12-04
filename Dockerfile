FROM debian:bookworm-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

RUN apt-get update \
    && apt-get install -y --no-install-recommends python3 python3-tk xvfb xauth \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY tnt_run.py tnt_gui.py test_tnt_run.py test_gui_smoke.py ./

RUN python3 -m unittest -v test_tnt_run.py \
    && xvfb-run -a python3 test_gui_smoke.py

CMD ["python3", "tnt_run.py", "gui"]
