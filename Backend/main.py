import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()
from api.routers import (
    ml,
    auth,
    employees,
    projects,
    dashboard,
    skills,
    analytics,
    system,
    notifications,
    audit,
    search,
    data_quality,
    executive,
    enterprise_intelligence,
    agent_mesh,
)

app = FastAPI(
    title="WorkforceIQ API",
    description="Enterprise Decision Support & Predictive Talent Intelligence APIs",
    version="1.0.0"
)

# Allow React frontend
cors_origins = ["http://localhost:5173", "http://localhost:3000"]
extra_origins = os.getenv("CORS_ORIGINS")
if extra_origins:
    cors_origins.extend([o.strip() for o in extra_origins.split(",") if o.strip()])

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_origin_regex=r"https://.*\.vercel\.app",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(employees.router)
app.include_router(projects.router)
app.include_router(dashboard.router)
app.include_router(skills.router)
app.include_router(analytics.router)
app.include_router(ml.router)
app.include_router(system.router)
app.include_router(notifications.router)
app.include_router(audit.router)
app.include_router(search.router)
app.include_router(data_quality.router)
app.include_router(executive.router, prefix="/api/v1/executive", tags=["Executive"])
app.include_router(enterprise_intelligence.router)
app.include_router(agent_mesh.router)
@app.get("/")
def health_check():
    return {
        "status": "online", 
        "system": "WorkforceIQ",
        "mode": "Decision Support"
    }
