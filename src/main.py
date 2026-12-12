from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict
from src.blast_engine import BlastImpactReport, CodeBlastRadiusEngine

app = FastAPI(
    title="Code Blast Radius Sentinel API",
    description="Zero-LLM AST & Graph-Based Change Impact Auditor",
    version="1.0.0",
)

engine = CodeBlastRadiusEngine(repo_dir="sample_repo")


class ChangeSimulationRequest(BaseModel):
    model_config = ConfigDict(strict=True)
    target_module: str


@app.get("/health")
def health_check():
    return {"status": "active", "modules_indexed": len(engine.get_all_modules())}


@app.get("/modules")
def list_modules():
    return {"modules": engine.get_all_modules()}


@app.post("/simulate-change", response_model=BlastImpactReport)
def simulate_code_change(payload: ChangeSimulationRequest):
    try:
        return engine.calculate_blast_radius(payload.target_module)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))