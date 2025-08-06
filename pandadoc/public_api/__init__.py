import requests
from typing import Dict, Any, Optional, Union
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

    def _do_post(
        self, 
        url: str, 
        payload: Dict[str, Any], 
        files: Optional[Dict[str, Any]] = None,
        params: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Make a POST request to the PandaDoc API.
        
        Args:
            url (str): API endpoint URL
            payload (Dict[str, Any]): Request payload
            files (Optional[Dict[str, Any]]): Files to upload
            params (Optional[Dict[str, Any]]): Query parameters
            
        Returns:
            Dict[str, Any]: API response
        """
        try:
            # Prepare headers
            headers = self.headers.copy()
            if files:
                # Remove Content-Type for multipart requests
                headers.pop("Content-Type", None)
            
            # Make the API request
            response = requests.post(
                f"{self.base_url}/{url}",
                json=payload if not files else None,
                data=payload if files else None,
                files=files,
                params=params,
                headers=headers,
                timeout=self.timeout,
            )

            # Raise an exception for bad status codes
            response.raise_for_status()

            # Return the response data
            return response.json()

        except requests.RequestException as e:
            print(f"Error making POST request to {url}: {e}")
            if hasattr(e, "response") and e.response is not None:
                print(f"Response status: {e.response.status_code}")
                print(f"Response body: {e.response.text}")
            raise

    def _do_put(self, url: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        """
        Make a PUT request to the PandaDoc API.
        """
        try:
            # Make the API request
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
            print(f"Error making PUT request to {url}: {e}")
            if hasattr(e, "response") and e.response is not None:
                print(f"Response status: {e.response.status_code}")
                print(f"Response body: {e.response.text}")
            raise

    def _do_get(
        self, 
        url: str, 
        params: Optional[Dict[str, Any]] = None,
        return_content: bool = False,
        version: Optional[str] = None
    ) -> Union[Dict[str, Any], bytes]:
        """
        Make a GET request to the PandaDoc API.
        
        Args:
            url (str): API endpoint URL
            params (Optional[Dict[str, Any]]): Query parameters
            return_content (bool): If True, return raw content instead of JSON
            version (Optional[str]): API version (e.g., 'v2')
            
        Returns:
            Union[Dict[str, Any], bytes]: API response
        """
        try:
            # Add version to URL if specified
            if version:
                url = f"{version}/{url}"
            
            response = requests.get(
                f"{self.base_url}/{url}",
                headers=self.headers,
                params=params,
                timeout=self.timeout,
            )

            response.raise_for_status()
            
            if return_content:
                return response.content
            else:
                return response.json()

        except requests.RequestException as e:
            print(f"Error making GET request to {url}: {e}")
            if hasattr(e, "response") and e.response is not None:
                print(f"Response status: {e.response.status_code}")
                print(f"Response body: {e.response.text}")
            raise

    def _do_patch(
        self, 
        url: str, 
        payload: Dict[str, Any],
        version: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Make a PATCH request to the PandaDoc API.
        
        Args:
            url (str): API endpoint URL
            payload (Dict[str, Any]): Request payload
            version (Optional[str]): API version (e.g., 'v2')
            
        Returns:
            Dict[str, Any]: API response
        """
        try:
            # Add version to URL if specified
            if version:
                url = f"{version}/{url}"
                
            response = requests.patch(
                f"{self.base_url}/{url}",
                json=payload,
                headers=self.headers,
                timeout=self.timeout,
            )

            response.raise_for_status()
            
            # Return JSON response if available, otherwise None
            if response.content:
                return response.json()
            else:
                return {}

        except requests.RequestException as e:
            print(f"Error making PATCH request to {url}: {e}")
            if hasattr(e, "response") and e.response is not None:
                print(f"Response status: {e.response.status_code}")
                print(f"Response body: {e.response.text}")
            raise

    def _do_delete(
        self, 
        url: str,
        version: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Make a DELETE request to the PandaDoc API.
        
        Args:
            url (str): API endpoint URL
            version (Optional[str]): API version (e.g., 'v2')
            
        Returns:
            Dict[str, Any]: API response
        """
        try:
            # Add version to URL if specified
            if version:
                url = f"{version}/{url}"
                
            response = requests.delete(
                f"{self.base_url}/{url}",
                headers=self.headers,
                timeout=self.timeout,
            )

            response.raise_for_status()
            
            # Return JSON response if available, otherwise empty dict
            if response.content:
                return response.json()
            else:
                return {}

        except requests.RequestException as e:
            print(f"Error making DELETE request to {url}: {e}")
            if hasattr(e, "response") and e.response is not None:
                print(f"Response status: {e.response.status_code}")
                print(f"Response body: {e.response.text}")
            raise
