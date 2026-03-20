import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.indicators import router

app = FastAPI(title="VN100 Market Breadth API", version="1.0.0")

# Fix CORS: cho phép mọi origin trong dev
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="", tags=["Indicators"])

@app.on_event("startup")
async def startup_check():
    data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
    required = [
        "Market_Breadth__aboveMA_VNINDEX_Data.csv",
        "VNINDEX_A-D_line_Data.csv",
        "NH_NL_Subtraction_VNINDEX_Data.csv",
        "market_breadth_vn100_returndaily_ADratio.csv",
        "market_breadth_vn100_quarterlyreturn.csv",
    ]
    missing = [f for f in required if not os.path.exists(os.path.join(data_dir, f))]
    if missing:
        print(f"\n THIEU FILE CSV: {missing}\n")
    else:
        print(f"\n Tat ca {len(required)} file CSV OK - API san sang\n")

@app.get("/")
async def root():
    return {"message": "VN100 Market Breadth API", "docs": "/docs"}
