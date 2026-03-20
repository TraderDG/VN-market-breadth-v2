from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from services.data_service import (
    get_ma_data,
    get_advance_decline,
    get_new_high_low,
    get_up_down_daily,
    get_up_down_quarterly,
    get_ad_ratio,
)

router = APIRouter()


def _filter_by_date(data: list[dict], start: Optional[str], end: Optional[str]) -> list[dict]:
    if start:
        data = [d for d in data if d['date'] >= start]
    if end:
        data = [d for d in data if d['date'] <= end]
    return data


@router.get("/ma")
async def get_ma(
    start: Optional[str] = Query(None, description="Start date YYYY-MM-DD"),
    end: Optional[str]   = Query(None, description="End date YYYY-MM-DD"),
):
    """% stocks above MA10, MA20, MA50, MA100, MA200 over time."""
    try:
        data = get_ma_data()
        return {"data": _filter_by_date(data, start, end)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/advance_decline")
async def get_ad_line(
    start: Optional[str] = Query(None),
    end: Optional[str]   = Query(None),
):
    """Advance/Decline cumulative line."""
    try:
        data = get_advance_decline()
        return {"data": _filter_by_date(data, start, end)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/new_high_low")
async def get_nhl(
    start: Optional[str] = Query(None),
    end: Optional[str]   = Query(None),
):
    """New High vs New Low counts per day."""
    try:
        data = get_new_high_low()
        return {"data": _filter_by_date(data, start, end)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/up_down_daily")
async def get_udd(
    start: Optional[str] = Query(None),
    end: Optional[str]   = Query(None),
):
    """Stocks up/down >2% daily."""
    try:
        data = get_up_down_daily()
        return {"data": _filter_by_date(data, start, end)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/up_down_quarterly")
async def get_udq(
    start: Optional[str] = Query(None),
    end: Optional[str]   = Query(None),
):
    """Stocks up/down >10% quarterly."""
    try:
        data = get_up_down_quarterly()
        return {"data": _filter_by_date(data, start, end)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/ad_ratio")
async def get_adr(
    start: Optional[str] = Query(None),
    end: Optional[str]   = Query(None),
):
    """A/D Ratio (5-day, 10-day)."""
    try:
        data = get_ad_ratio()
        return {"data": _filter_by_date(data, start, end)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health")
async def health():
    return {"status": "ok"}
