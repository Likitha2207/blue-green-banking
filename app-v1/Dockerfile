# ── Stage 1: Choose the base image ───────────────────────────────────────────
# We use a slim Python image to keep the size small.
# 'slim' means it has only what Python needs — no extra tools.
FROM python:3.11-slim

# ── Stage 2: Set the working directory ───────────────────────────────────────
# All commands will run from this folder INSIDE the container.
WORKDIR /app

# ── Stage 3: Copy and install dependencies FIRST ─────────────────────────────
# WHY FIRST? Docker caches layers. If requirements.txt doesn't change,
# Docker skips reinstalling packages — making builds much faster.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ── Stage 4: Copy application code ───────────────────────────────────────────
COPY app.py .

# ── Stage 5: Create a non-root user (Security Best Practice) ─────────────────
# NEVER run apps as root in production — security risk.
RUN useradd --create-home --shell /bin/bash appuser
USER appuser

# ── Stage 6: Expose the port ─────────────────────────────────────────────────
# This is documentation — tells Docker this container listens on 5000.
EXPOSE 5000

# ── Stage 7: Set environment variables ───────────────────────────────────────
ENV PORT=5000
ENV FLASK_ENV=production

# ── Stage 8: Run the application ─────────────────────────────────────────────
# We use gunicorn (production-grade server) instead of Flask's dev server.
# -w 2 = 2 worker processes
# -b = bind to all interfaces on port 5000
CMD ["gunicorn", "-w", "2", "-b", "0.0.0.0:5000", "app:app"]