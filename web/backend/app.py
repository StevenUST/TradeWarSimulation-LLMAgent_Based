"""FastAPI backend for the Trade War multi-agent simulation system."""

import os
import subprocess
import uuid
from datetime import datetime
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

PROJECT_ROOT = Path("/home/steventse7340/Projects/TradeWar-Rewrite")
FINAL_EVAL_DIR = PROJECT_ROOT / "final_evaluation"

app = FastAPI(title="TradeWar Simulation API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------------------------
# In-memory task store
# ---------------------------------------------------------------------------

tasks: dict[str, dict] = {}

# ---------------------------------------------------------------------------
# Schemas
# ---------------------------------------------------------------------------

SCENARIOS = {
    "TradeWar": {
        "label": "US-China Trade War (2018-2020)",
        "timelines": [
            "2018Feb", "2018Apr", "2018Jun", "2018Aug", "2018Nov",
            "2019Feb", "2019Apr", "2019Jun", "2019Aug", "2019Oct",
            "2020Jan", "2020Mar", "2020May", "2020Jul", "2020Sep", "2020Nov",
        ],
        "consultants": ["Economic", "PoliSocial", "ResourceTech", "TradeNetwork", "PolicyTools", "Historical"],
    },
    "TradeWar2025": {
        "label": "US-China Trade War (2025)",
        "timelines": ["2025Jan", "2025Mar", "2025May", "2025Jul"],
        "consultants": ["Economic", "PoliSocial", "ResourceTech", "TradeNetwork", "PolicyTools", "Historical"],
    },
    "Energy": {
        "label": "Energy Policy (2017-2024)",
        "timelines": [
            "2017Jan", "2018May", "2019Sep", "2021Jan", "2022Feb",
            "2022Aug", "2022Oct", "2023Jan", "2023Sep", "2024Jan",
        ],
        "consultants": ["Economic", "PoliSocial", "ResourceTech", "EnergyNetwork", "PolicyTools", "Historical"],
    },
    "B_TradeWar": {
        "label": "Baseline Trade War (no consultants)",
        "timelines": [
            "2018Feb", "2018Apr", "2018Jun", "2018Aug", "2018Nov",
            "2019Feb", "2019Apr", "2019Jun", "2019Aug", "2019Oct",
            "2020Jan", "2020Mar", "2020May", "2020Jul", "2020Sep", "2020Nov",
        ],
        "consultants": [],
    },
    "D_TradeWar": {
        "label": "Debate Trade War (alternate triggers)",
        "timelines": [
            "2018Feb", "2018Apr", "2018Jun", "2018Aug", "2018Nov",
            "2019Feb", "2019Apr", "2019Jun", "2019Aug", "2019Oct",
            "2020Jan", "2020Mar", "2020May", "2020Jul", "2020Sep", "2020Nov",
        ],
        "consultants": ["Economic", "PoliSocial", "ResourceTech", "TradeNetwork", "PolicyTools", "Historical"],
    },
}

MODELS = [
    {"id": "o3-mini", "label": "o3-mini"},
    {"id": "o4-mini-2025-04-16", "label": "o4-mini (2025-04-16)"},
    {"id": "gpt-4o-mini", "label": "GPT-4o mini"},
    {"id": "claude-3-5-haiku-20241022", "label": "Claude 3.5 Haiku"},
]


class RunRequest(BaseModel):
    scenario: str = "TradeWar"
    model: str = "o3-mini"
    temp: float = Field(default=1.0, ge=0.0, le=2.0)
    rounds_consultant: int = Field(default=10, ge=1)
    rounds_country: int = Field(default=10, ge=1)
    threshold: float = Field(default=0.5, ge=0.0, le=1.0)
    repeat: int = Field(default=1, ge=1)
    seed: int = Field(default=27)


# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------

@app.get("/api/scenarios")
def get_scenarios():
    return SCENARIOS


@app.get("/api/models")
def get_models():
    return MODELS


@app.post("/api/run")
def run_simulation(req: RunRequest):
    if req.scenario not in SCENARIOS:
        raise HTTPException(status_code=400, detail=f"Unknown scenario: {req.scenario}")

    valid_model_ids = {m["id"] for m in MODELS}
    if req.model not in valid_model_ids:
        raise HTTPException(status_code=400, detail=f"Unknown model: {req.model}")

    task_id = str(uuid.uuid4())

    cmd = [
        "python", "main.py",
        "--scenario", req.scenario,
        "--model", req.model,
        "--temp", str(req.temp),
        "--rounds_consultant", str(req.rounds_consultant),
        "--rounds_country", str(req.rounds_country),
        "--threshold", str(req.threshold),
        "--repeat", str(req.repeat),
        "--seed", str(req.seed),
    ]

    tasks[task_id] = {
        "id": task_id,
        "status": "pending",
        "command": cmd,
        "created_at": datetime.utcnow().isoformat(),
        "params": req.model_dump(),
        "process": None,
        "stdout": "",
        "stderr": "",
    }

    try:
        proc = subprocess.Popen(
            cmd,
            cwd=str(PROJECT_ROOT),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        tasks[task_id]["process"] = proc
        tasks[task_id]["status"] = "running"
    except Exception as exc:
        tasks[task_id]["status"] = "failed"
        tasks[task_id]["stderr"] = str(exc)

    return {"task_id": task_id, "status": tasks[task_id]["status"]}


@app.get("/api/tasks/{task_id}")
def get_task(task_id: str):
    task = tasks.get(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    proc: Optional[subprocess.Popen] = task.get("process")

    # Poll the process to refresh status
    if proc is not None and task["status"] == "running":
        retcode = proc.poll()
        if retcode is not None:
            stdout, stderr = proc.communicate()
            task["stdout"] = stdout
            task["stderr"] = stderr
            task["status"] = "completed" if retcode == 0 else "failed"
            task["return_code"] = retcode

    return {
        "id": task["id"],
        "status": task["status"],
        "created_at": task["created_at"],
        "params": task["params"],
        "stdout": task.get("stdout", ""),
        "stderr": task.get("stderr", ""),
        "return_code": task.get("return_code"),
    }


def _walk_results_dir() -> list[dict]:
    """Return a flat list of log files under final_evaluation/."""
    results = []
    if not FINAL_EVAL_DIR.is_dir():
        return results

    for path in sorted(FINAL_EVAL_DIR.rglob("*.log")):
        rel = path.relative_to(FINAL_EVAL_DIR)
        results.append({
            "path": str(rel),
            "size": path.stat().st_size,
            "modified": datetime.fromtimestamp(path.stat().st_mtime).isoformat(),
        })
    return results


@app.get("/api/results")
def list_results():
    return _walk_results_dir()


@app.get("/api/results/{path:path}")
def get_result(path: str):
    target = (FINAL_EVAL_DIR / path).resolve()

    # Ensure the resolved path is still inside final_evaluation/
    if not str(target).startswith(str(FINAL_EVAL_DIR.resolve())):
        raise HTTPException(status_code=403, detail="Access denied")

    if not target.is_file():
        raise HTTPException(status_code=404, detail="File not found")

    try:
        content = target.read_text(encoding="utf-8", errors="replace")
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

    return {"path": path, "content": content}
