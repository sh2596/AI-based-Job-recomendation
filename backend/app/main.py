from fastapi import FastAPI
from app.routers import auth, user, resume, job, match

app = FastAPI(title="Resume Match API")


app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(user.router, prefix="/user", tags=["user"])
app.include_router(resume.router, prefix="/resume", tags=["resume"])
app.include_router(job.router, prefix="/job", tags=["job"])
app.include_router(match.router, prefix="/match", tags=["match"])

@app.get("/")
def root():
    return {"msg": "Resume Match API — running"}
