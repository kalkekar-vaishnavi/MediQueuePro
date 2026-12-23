from fastapi import FastAPI


app = FastAPI(
    title="MediQueue Pro API",
    version="0.1.0",
)


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
