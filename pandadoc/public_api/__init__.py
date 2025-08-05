import requests
from typing import Dict, Any
from pandadoc.config import get_config


class PandaDocPublicAPIBase:

    def __init__(self):
        # Get configuration
        config = get_config()

        # Get API key and base URL from config
        api_key = config.pandadoc.api_key
        self.base_url = config.pandadoc.base_url
        self.timeout = config.pandadoc.timeout
        self.headers = {
            "Authorization": f"API-Key {api_key}",
            "Content-Type": "application/json",
        }

    def _do_post(self, url: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        """
        Make a POST request to the PandaDoc API.
        """
        try:
            # Make the API request to create the document
            response = requests.post(
                f"{self.base_url}/{url}",
                json=payload,
                headers=self.headers,
                timeout=self.timeout,
            )

            # Raise an exception for bad status codes
            response.raise_for_status()

            # Return the response data
            return response.json()

        except requests.RequestException as e:
            print(f"Error creating document: {e}")
            if hasattr(e, "response") and e.response is not None:
                print(f"Response status: {e.response.status_code}")
                print(f"Response body: {e.response.text}")
            raise

    def _do_put(self, url: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        """
        Make a PUT request to the PandaDoc API.
        """
        try:
            # Make the API request to create the document
            response = requests.put(
                f"{self.base_url}/{url}",
                json=payload,
                headers=self.headers,
                timeout=self.timeout,
            )

            # Raise an exception for bad status codes
            response.raise_for_status()

            # Return the response data
            return response.json()

        except requests.RequestException as e:
            print(f"Error upserting document: {e}")
            if hasattr(e, "response") and e.response is not None:
                print(f"Response status: {e.response.status_code}")
                print(f"Response body: {e.response.text}")
            raise

    def _do_get(self, url: str) -> Dict[str, Any]:
        """
        Make a GET request to the PandaDoc API.
        """
        try:
            response = requests.get(
                f"{self.base_url}/{url}",
                headers=self.headers,
                timeout=self.timeout,
            )

            response.raise_for_status()
            return response.json()

        except requests.RequestException as e:
            print(f"Error getting document status: {e}")
            if hasattr(e, "response") and e.response is not None:
                print(f"Response status: {e.response.status_code}")
                print(f"Response body: {e.response.text}")
            raise

    def _do_patch(self, url: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        """
        Make a PATCH request to the PandaDoc API.
        """
        print(f"Updating document {url} with payload {payload}")
        try:
            response = requests.patch(
                f"{self.base_url}/{url}",
                json=payload,
                headers=self.headers,
                timeout=self.timeout,
            )

            print(response)
            response.raise_for_status()
            if response.status_code == 201:
                return response.json()
            else:
                return None

        except requests.RequestException as e:
            print(f"Error updating document: {e}")
            if hasattr(e, "response") and e.response is not None:
                print(f"Response status: {e.response.status_code}")
                print(f"Response body: {e.response.text}")
            raise
