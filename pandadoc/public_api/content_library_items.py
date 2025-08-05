from typing import Dict, Any
from pandadoc.public_api import PandaDocPublicAPIBase


class PandaDocContentLibraryItemsAPI(PandaDocPublicAPIBase):

    def append_content_library_item(
        self,
        document_id: str,
        content_library_item_id: str,
        pages: list[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Append a content library item to a PandaDoc document.

        Args:
            document_id (str): The ID of the document to append content to
            content_library_item_id (str): The ID of the content library item to append
            pages (list, optional): List of pages to append the content to

        Returns:
            dict: Response from the PandaDoc API containing updated document information

        Raises:
            requests.RequestException: If the API request fails
            ValueError: If required parameters are missing
        """

        if not document_id:
            raise ValueError("document_id is required")

        if not content_library_item_id:
            raise ValueError("content_library_item_id is required")

        # Prepare the payload
        payload = {
            "cli": {
                "id": content_library_item_id,
                "pages": pages,
            }
        }

        return self._do_post(
            f"documents/{document_id}/append-content-library-item", payload
        )
