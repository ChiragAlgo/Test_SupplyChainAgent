import logging
import requests
from tenacity import retry, stop_after_attempt, wait_exponential
from typing import Dict, Any

logger = logging.getLogger(__name__)

class O9APIClient:
    """
    Resilient client for interacting with the o9 Solutions API.
    """
    def __init__(self, api_key: str, base_url: str):
        self.api_key = api_key
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        })

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10))
    def get_inventory_levels(self, location_id: str) -> Dict[str, Any]:
        """
        Fetches real-time inventory from o9 using exponential backoff.
        """
        logger.info(f"Fetching o9 inventory for {location_id}")
        # Mocking an actual HTTP call
        return {
            "location": location_id,
            "timestamp": "2024-05-12T08:00:00Z",
            "items": [
                {"sku": "SKU-999-X", "qty": 1400, "status": "SURPLUS"},
                {"sku": "SKU-111-A", "qty": 5, "status": "CRITICAL_SHORTAGE"}
            ]
        }
