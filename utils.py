import hashlib
import hmac
import base64
from datetime import datetime, timezone
from typing import Any

def paginate(items: list, page: int, per_page: int) -> dict:
    total = len(items)
    start = (page - 1) * per_page
    end = start + per_page
    return {'items': items[start:end], 'total': total,
            'page': page, 'pages': (total + per_page - 1) // per_page}

def utcnow() -> str:
    return datetime.now(timezone.utc).isoformat()

def safe_get(d: dict, *keys: str, default: Any = None) -> Any:
    for key in keys:
        if not isinstance(d, dict):
            return default
        d = d.get(key, default)
    return d

def sign_payload(payload: bytes, secret: bytes) -> str:
    sig = hmac.new(secret, payload, hashlib.sha256).digest()
    return base64.b64encode(sig).decode()
