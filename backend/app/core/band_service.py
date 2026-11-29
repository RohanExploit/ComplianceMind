"""
ComplianceMind — Band AI Integration Service
Connects ComplianceMind to Band AI (https://app.band.ai) for multi-agent
collaboration rooms, compliance escalations, and real-time status reporting.
"""
from typing import Optional
import httpx

from app.core.config import settings


class BandAIService:
    """Lightweight async client for Band AI Human/Agent API."""

    def __init__(self):
        self._base_url = settings.band_base_url.rstrip("/")
        self._api_key = settings.band_api_key
        self._connected = False
        self._profile: Optional[dict] = None
        self._default_room_id: Optional[str] = None
        self._last_error: Optional[str] = None

    @property
    def is_configured(self) -> bool:
        return bool(self._api_key)

    @property
    def is_connected(self) -> bool:
        return self._connected

    def _headers(self) -> dict[str, str]:
        return {
            "X-API-Key": self._api_key,
            "Content-Type": "application/json",
            "Accept": "application/json",
        }

    async def initialize(self) -> bool:
        """Verify Band AI credentials on startup."""
        if not self._api_key:
            self._connected = False
            self._last_error = "BAND_API_KEY not configured"
            return False

        try:
            async with httpx.AsyncClient(timeout=8.0) as client:
                resp = await client.get(
                    f"{self._base_url}/api/v1/me/profile",
                    headers=self._headers(),
                )
                if resp.status_code == 200:
                    payload = resp.json()
                    self._profile = payload.get("data", payload)
                    self._connected = True
                    self._last_error = None
                    handle = self._profile.get("handle", "unknown")
                    print(f"[BAND AI] Connected as @{handle} ({self._base_url})")
                    return True
                self._connected = False
                self._last_error = f"HTTP {resp.status_code}: {resp.text[:200]}"
                print(f"[BAND AI] Auth check failed: {self._last_error}")
                return False
        except Exception as e:
            self._connected = False
            self._last_error = str(e)
            print(f"[BAND AI] Connection error: {e}")
            return False

    async def get_status(self) -> dict:
        if self._api_key and not self._connected:
            await self.initialize()
        return {
            "configured": self.is_configured,
            "connected": self._connected,
            "base_url": self._base_url,
            "profile": {
                "handle": self._profile.get("handle"),
                "email": self._profile.get("email"),
                "id": self._profile.get("id"),
            } if self._profile else None,
            "default_room_id": self._default_room_id,
            "last_error": self._last_error,
        }

    async def list_rooms(self) -> dict:
        if not self._api_key:
            return {"ok": False, "error": "BAND_API_KEY not configured", "rooms": []}
        try:
            async with httpx.AsyncClient(timeout=8.0) as client:
                resp = await client.get(
                    f"{self._base_url}/api/v1/me/chats",
                    headers=self._headers(),
                )
                if resp.status_code == 200:
                    data = resp.json()
                    rooms = data.get("data", [])
                    if rooms and not self._default_room_id:
                        self._default_room_id = rooms[0].get("id")
                    return {"ok": True, "rooms": rooms, "metadata": data.get("metadata", {})}
                return {"ok": False, "status_code": resp.status_code, "error": resp.text[:300], "rooms": []}
        except Exception as e:
            return {"ok": False, "error": str(e), "rooms": []}

    async def create_room(self, title: str) -> dict:
        if not self._api_key:
            return {"ok": False, "error": "BAND_API_KEY not configured"}
        try:
            async with httpx.AsyncClient(timeout=8.0) as client:
                resp = await client.post(
                    f"{self._base_url}/api/v1/me/chats",
                    headers=self._headers(),
                    json={"title": title},
                )
                if resp.status_code in (200, 201):
                    data = resp.json().get("data", resp.json())
                    if isinstance(data, dict) and data.get("id"):
                        self._default_room_id = data["id"]
                    return {"ok": True, "room": data}
                return {"ok": False, "status_code": resp.status_code, "error": resp.text[:300]}
        except Exception as e:
            return {"ok": False, "error": str(e)}

    async def broadcast_compliance_alert(
        self,
        task_id: str,
        risk_level: str,
        risk_score: int,
        summary: str,
    ) -> dict:
        """
        Best-effort notification to Band AI for HIGH/CRITICAL compliance escalations.
        Never raises — safe to run as a background task.
        """
        if not self._api_key:
            return {"ok": False, "skipped": True, "reason": "BAND_API_KEY not configured"}

        try:
            if not self._default_room_id:
                rooms_res = await self.list_rooms()
                if not self._default_room_id:
                    created = await self.create_room("ComplianceMind Escalations")
                    if not created.get("ok"):
                        return created

            room_id = self._default_room_id
            if not room_id:
                return {"ok": False, "reason": "No Band AI room available"}

            message_body = (
                f"[ComplianceMind Alert | {risk_level} ({risk_score}/100)]\n"
                f"Case ID: {task_id}\n"
                f"Summary: {summary[:500]}"
            )
            async with httpx.AsyncClient(timeout=8.0) as client:
                resp = await client.post(
                    f"{self._base_url}/api/v1/me/chats/{room_id}/messages",
                    headers=self._headers(),
                    json={"content": message_body},
                )
                if resp.status_code in (200, 201):
                    return {"ok": True, "room_id": room_id, "response": resp.json()}
                return {"ok": False, "room_id": room_id, "status_code": resp.status_code, "error": resp.text[:300]}
        except Exception as e:
            return {"ok": False, "error": str(e)}


band_service = BandAIService()
