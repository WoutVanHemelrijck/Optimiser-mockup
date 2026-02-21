from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class OptimizeRequest(BaseModel):
    source_code: str


class OptimizeResponse(BaseModel):
    optimized_code: str


@app.post("/optimize")
def optimize(request: OptimizeRequest) -> OptimizeResponse:
    # Simple mock: return the code as-is with a comment prepended
    optimized = f"# Optimized by ecofy\n{request.source_code}"
    return OptimizeResponse(optimized_code=optimized)


@app.get("/")
def root():
    return {"status": "ok", "service": "ecofy-optimizer"}
