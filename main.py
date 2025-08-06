from fastapi import FastAPI, Request, Depends, HTTPException
from fastapi.responses import JSONResponse
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware

from data_collector import fetch_sector_data
from analyzer import analyze_data
from utils import generate_markdown_report, save_report_to_file
from auth import verify_token

app = FastAPI()
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, lambda r, e: JSONResponse(status_code=429, content={"detail": "Rate limit exceeded"}))

app.add_middleware(SlowAPIMiddleware)

security = HTTPBearer()

@app.get("/analyze/{sector}")
@limiter.limit("5/minute")
async def analyze_sector(
    request: Request,
    sector: str,
    credentials: HTTPAuthorizationCredentials = Depends(HTTPBearer())
):
    verify_token(credentials.credentials)
    try:
        raw_data = await fetch_sector_data(sector)
        analysis = await analyze_data(raw_data)
        markdown = generate_markdown_report(sector, analysis)
        
        save_report_to_file(sector, markdown)  

        return JSONResponse(content={"report": markdown})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))