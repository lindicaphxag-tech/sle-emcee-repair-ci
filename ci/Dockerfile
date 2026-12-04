FROM python:3.11-slim
RUN pip install --no-cache-dir numpy==2.2.0
WORKDIR /app
COPY clean /tests/clean
COPY emcee /app/emcee
COPY protocol.py /app/protocol.py
COPY probe.py /tests/probe.py
COPY grade.py /tests/grade.py
COPY patch_fix.py /tests/patch_fix.py
COPY patch_nearmiss.py /tests/patch_nearmiss.py
ARG FIX=0
ARG NEARMISS=0
RUN if [ "$FIX" = "1" ]; then python /tests/patch_fix.py /app/emcee; fi
RUN if [ "$NEARMISS" = "1" ]; then python /tests/patch_nearmiss.py /app/emcee; fi
RUN mkdir -p /app/output /logs/verifier
CMD ["sh", "-c", "python /tests/grade.py; rc=$?; echo exit=$rc; exit $rc"]
