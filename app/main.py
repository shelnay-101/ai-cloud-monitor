from pathlib import Path
from fastapi.responses import FileResponse
from app.database import get_incident
from app.database import update_incident_analysis
from app.database import save_incident, get_incidents
from app.database import save_incident
from pg8000.dbapi import Error as DatabaseError
from app.ai_analyzer import analyze_anomalies
from google.genai.errors import APIError
from app.anomaly_detector import detect_anomalies
from app.prometheus_metrics import collect_prometheus_metrics
from prometheus_client import CONTENT_TYPE_LATEST
from fastapi.responses import Response

from app.docker_monitor import (
    get_containers,
    get_container_stats
)

from docker.errors import DockerException
from fastapi import HTTPException
from fastapi import FastAPI

from app.metrics import (
    get_system_metrics,
    get_network_metrics,
    get_uptime,
    get_process_metrics
)

app = FastAPI(title="AI Cloud Infrastructure Monitor")
BASE_DIR = Path(__file__).resolve().parent.parent


@app.get("/")
def home():
    return {
        "message": "Welcome to AI Cloud Infrastructure Monitor"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/metrics/system")
def system_metrics():
    return get_system_metrics()
    
@app.get("/metrics/network")
def network_metrics():
    return get_network_metrics()


@app.get("/metrics/uptime")
def uptime():
    return get_uptime()


@app.get("/metrics/processes")
def process_metrics():
    return get_process_metrics()
    
@app.get("/metrics/containers")
def container_metrics():

    try:
        return get_containers()

    except DockerException:
        raise HTTPException(
            status_code=503,
            detail="Docker Engine is unavailable"
        )
        
@app.get("/metrics/containers/stats")
def container_stats():

    try:
        return get_container_stats()

    except DockerException:
        raise HTTPException(
            status_code=503,
            detail="Unable to collect container statistics"
        )
        
@app.get("/metrics")
def prometheus_metrics():

    return Response(
        content=collect_prometheus_metrics(),
        media_type=CONTENT_TYPE_LATEST
    )
    
@app.get("/anomalies")
def anomalies():

    try:
        return detect_anomalies()

    except DockerException:
        raise HTTPException(
            status_code=503,
            detail="Docker monitoring unavailable"
        )
        
@app.post("/anomalies/analyze")
def analyze():

    try:
        data = detect_anomalies()

        analysis = analyze_anomalies(data)
        
        incident_id = None

        if data["anomalies"]:
            incident_id = save_incident(data, analysis)

        return {
            "incident_id": incident_id,
            "status": data["status"],
            "anomalies": data["anomalies"],
            "analysis": analysis
        }

    except DockerException:
        raise HTTPException(
            status_code=503,
            detail="Docker monitoring unavailable"
        )

    except APIError:
        raise HTTPException(
            status_code=502,
            detail="Gemini API request failed"
        )

    except RuntimeError as error:
        raise HTTPException(
            status_code=503,
            detail=str(error)
        )
        
    except DatabaseError:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        )
        
@app.get("/incidents")
def incident_history():

    try:
        incidents = get_incidents()

        return {
            "total_incidents": len(incidents),
            "incidents": incidents
        }

    except (DatabaseError, RuntimeError):
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        )
        
@app.post("/incidents/{incident_id}/analyze")
def analyze_incident(incident_id: int):

    try:
        incident = get_incident(incident_id)

        if incident is None:
            raise HTTPException(
                status_code=404,
                detail="Incident not found"
            )

        if incident["analysis"]:
            return {
                "incident_id": incident_id,
                "analysis": incident["analysis"],
                "cached": True
            }

        data = {
            "status": incident["severity"],
            "anomalies": incident["anomalies"]
        }

        analysis = analyze_anomalies(data)

        update_incident_analysis(
            incident_id,
            analysis
        )

        return {
            "incident_id": incident_id,
            "analysis": analysis,
            "cached": False
        }

    except DatabaseError:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        )

    except (APIError, RuntimeError):
        raise HTTPException(
            status_code=502,
            detail="AI analysis unavailable"
        )
        
@app.get("/dashboard")
def dashboard():
    return FileResponse(
        BASE_DIR / "frontend" / "index.html"
    )