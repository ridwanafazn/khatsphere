# API Contract

**Service:** Khatsphere inference API
**Branch:** `api`
**Base URL (local):** `http://127.0.0.1:8000`
**Base URL (production):** TBD (Railway)
**Version:** v1 (MVP)

## Authentication

No authentication in the MVP. If the API becomes public at scale, add an API key
or platform-level rate limiting.

## Endpoints

### `GET /health`

Liveness and readiness information.

**Response `200`**

```json
{
  "status": "ok",
  "model_loaded": false,
  "model_version": null
}
```

`model_loaded` is `false` until weights are published. The endpoint must not
require TensorFlow to be importable.

### `GET /classes`

Returns the six supported styles. The Flutter app uses this to render labels and
descriptions.

**Response `200`**

```json
{
  "classes": [
    {
      "id": 0,
      "slug": "naskh",
      "name": "Naskh",
      "arabic": "نسخ",
      "description": "Clear, cursive script used for body text and Quranic manuscripts."
    }
  ],
  "count": 6
}
```

### `POST /predict`

Classifies one image.

**Request**

- Content type: `multipart/form-data`
- Field: `file` (required)
- Accepted MIME types: `image/jpeg`, `image/png`, `image/webp`
- Maximum size: 5 MB (configurable with `MAX_UPLOAD_MB`)

```bash
curl -X POST http://127.0.0.1:8000/predict \
  -F "file=@samples/naskh_0001.jpg"
```

**Response `200`**

```json
{
  "prediction": {
    "id": 0,
    "slug": "naskh",
    "name": "Naskh",
    "confidence": 0.91
  },
  "top_k": [
    { "id": 0, "slug": "naskh", "name": "Naskh", "confidence": 0.91 },
    { "id": 1, "slug": "thuluth", "name": "Thuluth", "confidence": 0.06 },
    { "id": 4, "slug": "riqah", "name": "Riq'ah", "confidence": 0.02 }
  ],
  "model_version": "v0.1.0"
}
```

**Response `503` — model not available**

```json
{
  "detail": "Model weights are not available yet. Publish them to Hugging Face Hub and set MODEL_REPO_ID."
}
```

**Response `400` — unreadable image**

```json
{ "detail": "The uploaded file could not be decoded as an image." }
```

**Response `413` — too large**

```json
{ "detail": "File exceeds the 5 MB limit." }
```

**Response `415` — unsupported type**

```json
{ "detail": "Unsupported image type. Use JPEG, PNG, or WebP." }
```

## Health and readiness

- `/health` returns `200` when the process is alive.
- `model_loaded` indicates whether inference is possible.
- Railway health check: `GET /health`.

## Limits

| Limit | Value |
| --- | --- |
| Max upload | 5 MB |
| Accepted formats | JPEG, PNG, WebP |
| Images per request | 1 |
| Timeout (client) | 30 s |
| Persistence | None; images are processed in memory |

## Error format

All errors use FastAPI's default shape:

```json
{ "detail": "Human-readable message." }
```

## Versioning

- API version is part of the URL only when a breaking change is introduced
  (`/v2/predict`).
- `model_version` is included in every prediction response.
- The Flutter client should tolerate unknown fields.

## Flutter integration notes

- Use `http.MultipartRequest` with field name `file`.
- Set `API_BASE_URL` via `--dart-define`.
- Android emulator: `http://10.0.2.2:8000`.
- Physical device: use the host machine's LAN IP.
- Show a retry action for network errors and a clear message for `503`.
- Do not send images larger than 5 MB; downscale on the client if needed.
