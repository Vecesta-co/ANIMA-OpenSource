# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# ═══════════════════════════════════════════════════════════════════════

# Stage 1: Builder
FROM python:3.12-slim as builder

WORKDIR /app
COPY requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt

# Stage 2: Runtime
FROM python:3.12-slim as runtime

# Metadata
LABEL maintainer="Vecêstá.co <research@vecesta-co.com>"
LABEL org.opencontainers.image.title="ANIMA-OS"
LABEL org.opencontainers.image.description="The Open Emotion Architecture for LLMs"

WORKDIR /app

# Copy installed dependencies from builder
COPY --from=builder /root/.local /root/.local
ENV PATH=/root/.local/bin:$PATH

# Copy application code
COPY . .

# Create non-root user
RUN useradd -m anima && chown -R anima:anima /app
USER anima

# Application ports
EXPOSE 8888

# Command banner
# Constructed and Owned by Vecêstá.co
CMD ["uvicorn", "anima.api.main:app", "--host", "0.0.0.0", "--port", "8888"]
