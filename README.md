# VMS Operations Health Dashboard

## English — technical overview

A Python/FastAPI demonstration of **operational observability for video management systems**. It aggregates synthetic health probes for video workers and analytics modules and exposes an operational snapshot suitable for a monitoring integration.

### What this demonstrates

- A structured probe model for worker state, expected/running cameras, frame age, inference latency, restarts and alert-channel status.
- Issue classification and aggregate HEALTHY/DEGRADED/CRITICAL states.
- Alert-silence classification to illustrate the difference between a quiet module and one needing investigation.
- Prometheus-style metrics via a plain-text endpoint.

```mermaid
flowchart LR
    A[Synthetic module probes] --> B[Issue classification]
    B --> C[FastAPI operational snapshot]
    A --> D[Alert-silence analysis]
    A --> E[Prometheus-style metrics]
    C --> F[Monitoring consumer]
    D --> F
    E --> F
```

**Scope and limitations:** all probe values are synthetic and the service does not collect live telemetry from servers. No performance claims or production SLA are implied. The current alert-silence classifier is illustrative; real monitoring would need stronger validation of alert-channel health, freshness and historical baselines.

### Try the demo

Use the installation commands below and open [local API documentation](http://127.0.0.1:8014/docs) or query:

```bash
curl http://127.0.0.1:8014/api/operations/snapshot
curl http://127.0.0.1:8014/api/alerts/silence-check
curl http://127.0.0.1:8014/metrics
```

Related: [AVM video analytics MVP](https://github.com/Elineison/portfolio-vms-analytics-demo) · [Elevator analytics](https://github.com/Elineison/elevator-dwell-analytics) · [Engineering portfolio](https://elineison.github.io/)

---

## Português — documentação técnica

Módulo FastAPI que representa a camada de saúde operacional para servidores VMS, workers de stream e módulos de detecção.

## O Que Significa VMS Aqui

VMS significa Sistema de Gerenciamento de Vídeo: a camada que centraliza câmeras, DVRs/NVRs, streams ao vivo, gravações, eventos, alertas e integrações. Neste repositório, o foco é acompanhar se essa base operacional e os módulos conectados continuam entregando vídeo, eventos, métricas e alertas corretamente.

## O Que o Sistema Faz

- Consolida status de módulos de elevador, acesso carona e calçadas.
- Mostra câmeras esperadas, câmeras rodando, idade de frames, latência de inferência e restarts.
- Identifica problemas como worker offline, câmera sem frame recente, inferência lenta e canal de alerta com falha.
- Inclui checagem de silêncio de alerta para diferenciar ausência real de eventos de falha operacional.
- Expõe métricas no formato Prometheus.

## Contexto Representado

- Servidores VMS com Hikvision e Intelbras.
- Workers de streaming em tempo real.
- Módulos de detecção integrados à operação.
- APIs de saúde para suporte e diagnóstico.

## Endpoints

- `GET /` - página simples com links do módulo.
- `GET /api/modules` - status individual dos módulos.
- `GET /api/operations/snapshot` - visão consolidada da operação.
- `GET /api/alerts/silence-check` - análise de silêncio de alerta.
- `GET /api/health` - saúde geral.
- `GET /metrics` - métricas estilo Prometheus.

## Rodar Localmente

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8014
```

## Testar

```bash
curl http://127.0.0.1:8014/api/modules
curl http://127.0.0.1:8014/api/operations/snapshot
curl http://127.0.0.1:8014/api/alerts/silence-check
curl http://127.0.0.1:8014/metrics
```

## Escopo Público

Todos os módulos, contadores, latências e históricos são sintéticos. Não há logs reais, IPs privados, credenciais, dashboards internos, SDKs proprietários, destinos de alerta ou dados de clientes.

## Engineering verification / Verificação técnica

Run from the repository root in a Python 3.12 virtual environment (execute na raiz do repositório):

```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
```

Tests use synthetic inputs and do not require production credentials, external camera feeds or model downloads. / Os testes utilizam entradas sintéticas, sem credenciais de produção, câmeras externas ou download de modelos.

[Architecture decision record / Decisão de arquitetura (ADR)](docs/adr/0001-public-demo-boundaries.md)
