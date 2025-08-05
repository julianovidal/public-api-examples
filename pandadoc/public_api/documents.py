from typing import Dict, Any, Optional
from pandadoc.public_api import PandaDocPublicAPIBase


class PandaDocDocumentsAPI(PandaDocPublicAPIBase):

    def create_document_from_template(
        self,
        template_id: str,
        name: str,
        recipients: list,
        metadata: Optional[Dict[str, Any]] = None,
        tags: Optional[list] = None,
        folder_uuid: Optional[str] = None,
        content_placeholders: Optional[list] = None,
    ) -> Dict[str, Any]:
        """
        Create a PandaDoc document from a template using the PandaDoc API.

        Args:
            template_id (str): The ID of the template to use
            name (str): Name of the document
            recipients (list): List of recipient dictionaries with email and role
            metadata (dict, optional): Additional metadata for the document
            tags (list, optional): Tags to apply to the document
            folder_uuid (str, optional): UUID of the folder to create the document in
            content_placeholders (list, optional): List of content placeholders to use in the document

        Returns:
            dict: Response from the PandaDoc API containing document information

        Raises:
            requests.RequestException: If the API request fails
            ValueError: If required parameters are missing
        """

        # Prepare the request payload
        payload = {"name": name, "template_uuid": template_id, "recipients": recipients}

        # Add optional parameters if provided
        if metadata:
            payload["metadata"] = metadata

        if tags:
            payload["tags"] = tags

        if folder_uuid:
            payload["folder_uuid"] = folder_uuid

        if content_placeholders:
            payload["content_placeholders"] = content_placeholders

        return self._do_post("documents", payload)

    def get_document_status(self, document_id: str) -> Dict[str, Any]:
        """
        Get the status of a PandaDoc document.

        Args:
            document_id (str): The ID of the document to check

        Returns:
            dict: Response from the PandaDoc API containing document status
        """

        return self._do_get(f"documents/{document_id}")

    def get_document_details(self, document_id: str) -> Dict[str, Any]:
        """
        Get the content details of a PandaDoc document including texts, tables, and images.

        Args:
            document_id (str): The ID of the document to retrieve content for

        Returns:
            dict: Document content details including texts, tables, images, and other content elements

        Raises:
            requests.RequestException: If the API request fails
            ValueError: If document_id is not provided
        """
        if not document_id:
            raise ValueError("document_id is required")

        return self._do_get(f"documents/{document_id}/details")

    def update_document(
        self,
        document_id: str,
        name: Optional[str] = None,
        recipients: Optional[list] = None,
        metadata: Optional[Dict[str, Any]] = None,
        tags: Optional[list] = None,
        status: Optional[str] = None,
        texts: Optional[list[Dict[str, Any]]] = None,
        tables: Optional[list[Dict[str, Any]]] = None,
        images: Optional[list[Dict[str, Any]]] = None,
    ) -> Dict[str, Any]:
        """
        Update a PandaDoc document.

        Args:
            document_id (str): The ID of the document to update
            name (str, optional): New name for the document
            recipients (list, optional): Updated list of recipients
            metadata (dict, optional): Updated metadata for the document
            tags (list, optional): Updated tags for the document
            status (str, optional): New status for the document (draft, sent, etc.)
            texts (list, optional): Updated list of texts
            tables (list, optional): Updated list of tables
            images (list, optional): Updated list of images

        Returns:
            dict: Response from the PandaDoc API containing updated document information

        Raises:
            requests.RequestException: If the API request fails
            ValueError: If document_id is not provided
        """

        if not document_id:
            raise ValueError("document_id is required")

        # Prepare the update payload with only provided fields
        payload = {}

        if name is not None:
            payload["name"] = name

        if recipients is not None:
            payload["recipients"] = recipients

        if metadata is not None:
            payload["metadata"] = metadata

        if tags is not None:
            payload["tags"] = tags

        if status is not None:
            payload["status"] = status

        if texts is not None:
            payload["texts"] = texts

        if tables is not None:
            payload["tables"] = tables

        if images is not None:
            payload["images"] = images

        # If no fields to update, return current document info
        if not payload:
            return self.get_document_status(document_id)

        return self._do_patch(f"documents/{document_id}", payload)
