from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import engine, Base
from app.routers import auth, users, reports, family, visualization, admin, institutions

Base.metadata.create_all(bind=engine)

app = FastAPI(title="体检评价与健康档案系统", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(reports.router)
app.include_router(family.router)
app.include_router(visualization.router)
app.include_router(admin.router)
app.include_router(institutions.router)


@app.get("/api/health")
def health_check():
    return {"status": "ok", "message": "体检评价与健康档案系统运行正常"}
