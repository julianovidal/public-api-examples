from typing import Dict, Any, Optional
from pandadoc.public_api import PandaDocPublicAPIBase


class PandaDocQuotesAPI(PandaDocPublicAPIBase):

    def update_quote(
        self,
        document_id: str,
        quote_id: str,
        sections: list[Dict[str, Any]],
    ) -> Dict[str, Any]:
        """
        Update a quote within a PandaDoc document.

        Args:
            document_id (str): The ID of the document containing the quote.
            quote_id (str): The ID of the quote to update.
            sections (list[dict]): List of section dictionaries representing the quote's content.

        Returns:
            dict: Response from the PandaDoc API containing updated quote information.

        Raises:
            ValueError: If document_id or quote_id is not provided.
            requests.RequestException: If the API request fails.
        """

        if not document_id or not quote_id:
            raise ValueError("document_id and quote_id are required")

        # Prepare the update payload with only provided fields
        payload = {
            "sections": sections,
            "settings": {
                "selection_type": "custom",
            },
        }

        return self._do_put(f"documents/{document_id}/quotes/{quote_id}", payload)
