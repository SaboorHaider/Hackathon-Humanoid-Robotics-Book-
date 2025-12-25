from fastapi import FastAPI
from src.api.health import router as health_router
from src.api.rag_router import router as rag_router
from src.api.config_router import router as config_router
from src.api.query_router import router as query_router

app = FastAPI(
    title="RAG Agent API",
    description="AI agent that answers questions using retrieved book context",
    version="0.1.0"
)

# Include the routers
app.include_router(health_router)
app.include_router(rag_router)
app.include_router(config_router)
app.include_router(query_router)

@app.get("/")
async def root():
    return {"message": "RAG Agent API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
