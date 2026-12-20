"""Development entry point: python run.py."""
import uvicorn

if __name__ == "__main__":
    # TODO: read host/port from settings
    uvicorn.run("app.main:app", host="127.0.0.1", port=8080, reload=True)
