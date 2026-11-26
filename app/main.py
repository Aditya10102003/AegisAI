from fastapi import FastAPI
from app.api.access_grants import router as access_grants_router
from app.api.employees import router as employees_router
from app.api.audit_logs import router as audit_logs_router
from fastapi.middleware.cors import CORSMiddleware


from app.api.access_reviews import (
    router as access_reviews_router
)
app = FastAPI( 
    title="AegisAI",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    employees_router,
    prefix="/api",
    tags=["Employees"]
)
app.include_router(
    access_grants_router,
    prefix="/api",
    tags=["Access Grants"]
)
app.include_router(
    audit_logs_router,
    prefix="/api",
    tags=["Audit Logs"]
)
app.include_router(
    access_reviews_router,
    prefix="/api",
    tags=["Access Reviews"]
)

from app.api.security_incidents import (
    router as security_incidents_router
)

app.include_router(
    security_incidents_router,
    prefix="/api",
    tags=["Security Incidents"]
)


from app.api.roles import router as roles_router
app.include_router(
    roles_router,
    prefix="/api",
    tags=["Roles"]
)

from app.api.authorization import router as authorization_router

app.include_router(
    authorization_router,
    prefix="/api",
    tags=["Authorization"]
)
from app.api.access_requests import router as access_requests_router

app.include_router(
    access_requests_router,
    prefix="/api",
    tags=["Access Requests"]
)

from app.api.resources import (
    router as resources_router
)

app.include_router(
    resources_router,
    prefix="/api",
    tags=["Resources"]
)

from app.api.dashboard import (
    router as dashboard_router
)

app.include_router(
    dashboard_router,
    prefix="/api",
    tags=["Dashboard"]
)

from app.api.risk_profiles import (
    router as risk_profiles_router
)

app.include_router(
    risk_profiles_router,
    prefix="/api",
    tags=["Risk Profiles"]
)

from app.api.recommendations import (
    router as recommendation_router
)

app.include_router(
    recommendation_router,
    prefix="/api",
    tags=["AI Recommendations"]
)

from app.api.recommendations_v2 import (
    router as recommendation_v2_router
)

app.include_router(
    recommendation_v2_router,
    prefix="/api",
    tags=["AI Risk Engine"]
)

from app.api.policies import (
    router as policy_router
)

app.include_router(
    policy_router,
    prefix="/api",
    tags=["Policies"]
)

from app.api.explain_risk import (
    router as explain_risk_router
)

app.include_router(
    explain_risk_router,
    prefix="/api",
    tags=["Risk Explanation"]
)

from app.api.analyst_reports import (
    router as analyst_report_router
)

app.include_router(
    analyst_report_router,
    prefix="/api",
    tags=["Analyst Reports"]
)

from app.api.security_assessment import (
    router as security_assessment_router
)

app.include_router(
    security_assessment_router,
    prefix="/api",
    tags=["Security Assessment"]
)

from app.api.rag import (
    router as rag_router
)

app.include_router(
    rag_router,
    prefix="/api",
    tags=["RAG"]
)

from app.api.llm_security_assessment import (
    router as llm_security_assessment_router,
)

app.include_router(
    llm_security_assessment_router,
    prefix="/api",
    tags=["LLM Security Assessment"],
)

from app.api.security_copilot import (
    router as security_copilot_router
)

app.include_router(
    security_copilot_router,
    prefix="/api",
    tags=["Security Copilot"],
)

from app.api.access_groups import (
    router as access_groups_router
)
app.include_router(
    access_groups_router,
    prefix="/api",
    tags=["Access Groups"],
)

from app.api.group_memberships import (
    router as
    group_membership_router
)

app.include_router(
    group_membership_router,
    prefix="/api",
    tags=["Group Memberships"],
)

from app.api.group_resources import (
    router as
    group_resource_router
)

app.include_router(
    group_resource_router,
    prefix="/api",
    tags=["Group Resources"],
)

from app.api.access_relevance import (
    router as access_relevance_router
)

app.include_router(
    access_relevance_router,
    prefix="/api",
    tags=["Access Relevance"],
)

from app.api.revocations import (
    router as revocation_router
)

app.include_router(
    revocation_router,
    prefix="/api",
    tags=["Revocations"],
)
from app.api.access_extension import (
    router as access_extension_router
)
app.include_router(
    access_extension_router,
    prefix="/api",
    tags=["Access Extension"],
)

from app.api.security_assessment_v2 import (
    router as
    security_assessment_v2_router
)
app.include_router(
    security_assessment_v2_router,
    prefix="/api",
    tags=["Security Assessment"],
)

from app.api.analyst_report1 import (
    router as analyst_report1_router
)
app.include_router(
    analyst_report1_router,
    prefix="/api",
    tags=["Analyst Report AI"],
)
from app.api.langgraph_test import (
    router as langgraph_router
)

app.include_router(
    langgraph_router,
    prefix="/api",
    tags=["LangGraph"],
)

from app.api.employees_lookup import (
    router as
    employees_lookup_router
)

app.include_router(
    employees_lookup_router,
    prefix="/api",
    tags=["Employees"],
)

from app.api.auth import (
    router as auth_router
)

app.include_router(
    auth_router,
    prefix="/api",
    tags=["Authentication"],
)


@app.get("/")
def root():
    return {"message": "AegisAI IAM Platform"}


@app.get("/health")
def health():
    return {"status": "healthy"}

