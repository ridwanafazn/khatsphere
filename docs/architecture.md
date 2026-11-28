# Architecture

## System overview

```mermaid
flowchart LR
    subgraph Client
        A[Flutter mobile app<br/>branch: app]
    end

    subgraph Serving
        B[FastAPI inference service<br/>branch: api<br/>Railway]
        C[(Model weights<br/>Hugging Face Hub)]
    end

    subgraph Training
        D[(Dataset<br/>Hugging Face Datasets)]
        E[Training and evaluation<br/>branch: main]
    end

    A -->|HTTPS multipart| B
    B -->|load and cache| C
    E -->|publish| C
    E -->|read| D
```

## Components

| Component | Branch | Responsibility |
| --- | --- | --- |
| Flutter app | `app` | Image picker, upload, result screen, style explainer |
| FastAPI service | `api` | Validation, preprocessing, inference, response schema |
| ML pipeline | `main` | Dataset audit, training, evaluation, export |
| Model registry | Hugging Face Hub | Versioned weights and model card |
| Data registry | Hugging Face Datasets | Versioned images and manifests |

## Inference flow

```mermaid
sequenceDiagram
    participant App
    participant API
    participant Loader as Model loader
    participant Model as TensorFlow model

    App->>API: POST /predict (image)
    API->>API: Validate MIME type and size
    API->>Loader: get_model()
    alt weights available
        Loader->>Model: load from cache / HF Hub
        Loader-->>API: model
        API->>Model: preprocess + predict
        Model-->>API: probabilities
        API-->>App: 200 {prediction, top_k, model_version}
    else weights unavailable
        Loader-->>API: ModelUnavailable
        API-->>App: 503 {detail}
    end
```

## Deployment

| Environment | Component | Notes |
| --- | --- | --- |
| Local | API + Flutter | `uvicorn` on port 8000; Android emulator uses `10.0.2.2` |
| Production | API on Railway | Docker image, environment variables, health check |
| Registry | HF Hub | Weights downloaded at cold start and cached |
| Data | HF Datasets | Not mounted into the API; training only |

### Environment variables

| Variable | Required | Purpose |
| --- | --- | --- |
| `MODEL_REPO_ID` | Yes (prod) | Hugging Face repository, e.g. `ridwanafazn/khatsphere-classifier` |
| `MODEL_FILENAME` | Yes (prod) | Weights filename, e.g. `model.keras` |
| `HF_TOKEN` | If private | Read token for the model repository |
| `MAX_UPLOAD_MB` | No | Upload limit, default 5 |
| `LOG_LEVEL` | No | API log level, default `info` |

## Reliability and failure modes

- **Model unavailable:** `/predict` returns 503; `/health` reports
  `model_loaded: false`; the app shows a clear message.
- **Invalid image:** 415 for unsupported MIME types; 400 for unreadable images.
- **Oversized upload:** 413 before decoding the image.
- **Cold start:** the first request may take longer while weights download; the
  loader caches the model in process memory.
- **Model drift:** every response includes `model_version`; the app can display
  it in debug mode.

## Security and privacy

- The API does not persist uploaded images; they are processed in memory.
- Do not log image bytes or personal metadata.
- Rate limiting is handled at the platform layer (Railway) or a reverse proxy.
- CORS is restricted to the app's known origins; mobile clients are not subject
  to browser CORS, but a public API should still limit abuse.
- No authentication in the MVP; add an API key if usage grows.

## Repository layout

| Path | Branch | Contents |
| --- | --- | --- |
| `ml/` | `main` | Package, tests, notebooks, scripts |
| `docs/` | `main` | Methodology, dataset/model cards, ADRs |
| `data/` | `main` | Data layout and manifests (images gitignored) |
| `services/api/` | `api` | FastAPI app, tests, Dockerfile |
| `apps/mobile/` | `app` | Flutter project |

See [`branch-strategy.md`](branch-strategy.md) for the branch workflow.
