# forex_highlights/services.py
import requests
from django.conf import settings
from django.core.cache import cache

DEFAULT_TIMEOUT = 8  # seconds

def _get(url, params):
    try:
        r = requests.get(url, params=params, timeout=DEFAULT_TIMEOUT)
        r.raise_for_status()
        data = r.json()
        # currencylayer returns {"success": false, "error": {...}} on errors
        if isinstance(data, dict) and data.get("success") is False:
            raise RuntimeError(data.get("error", {}).get("info", "API error"))
        return data
    except Exception as e:
        raise RuntimeError(f"Forex API request failed: {e}")

def get_live():
    key = "fx:live"
    data = cache.get(key)
    if data: 
        return data
    url = f"{settings.FOREX_API_BASE}/live"
    params = {"access_key": settings.FOREX_API_KEY, "format": "1"}
    data = _get(url, params)
    cache.set(key, data, settings.FOREX_CACHE_TTL)
    return data

def get_historical(date_str=None):
    key = f"fx:hist:{date_str or settings.FOREX_HIST_DATE}"
    data = cache.get(key)
    if data:
        return data
    url = f"{settings.FOREX_API_BASE}/historical"
    params = {"access_key": settings.FOREX_API_KEY, "format": "1", "date": date_str or settings.FOREX_HIST_DATE}
    data = _get(url, params)
    cache.set(key, data, settings.FOREX_CACHE_TTL)
    return data
