import os
import sys

# Force Python to look at the current working directory first
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from fastapi import FastAPI
    from fastapi.middleware.cors import CORSMiddleware
    from fastapi.staticfiles import StaticFiles
    from fastapi.responses import FileResponse
    from dotenv import load_dotenv
    import uvicorn

    load_dotenv()

    # Import your services and routes directly
    from app.routes.chat import router as chat_router

    app = FastAPI(title="Kratos RAG Engine")

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(chat_router)

    # Resolve absolute path for frontend static assets
    base_path = os.path.dirname(os.path.abspath(__file__))
    frontend_path = os.path.join(base_path, "frontend")

    if os.path.exists(frontend_path):
        app.mount("/static", StaticFiles(directory=frontend_path), name="static")
        
        @app.get("/")
        def serve_index():
            return FileResponse(os.path.join(frontend_path, "index.html"))

    if __name__ == "__main__":
        print("\n[STARTING] Initializing Uvicorn Server Loop...")
        uvicorn.run(app, host="127.0.0.1", port=8000, log_level="debug")

except Exception as fatal_error:
    print("\n[CRITICAL ERROR CAUGHT DURING BOOTSTRAP]:")
    import traceback
    traceback.print_exc()
    input("\nPress Enter to exit...")