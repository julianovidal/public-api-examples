from typing import Dict, Any, Optional, List, Union, BinaryIO
from enum import Enum
from pandadoc.public_api import PandaDocPublicAPIBase


class DocumentStatus(Enum):
    """Enumeration of possible document statuses in PandaDoc."""
    UPLOADED = "document.uploaded"
    ERROR = "document.error"
    DRAFT = "document.draft"
    SENT = "document.sent"
    VIEWED = "document.viewed"
    WAITING_APPROVAL = "document.waiting_approval"
    REJECTED = "document.rejected"
    APPROVED = "document.approved"
    WAITING_PAY = "document.waiting_pay"
    PAID = "document.paid"
    COMPLETED = "document.completed"
    VOIDED = "document.voided"
    DECLINED = "document.declined"
    EXTERNAL_REVIEW = "document.external_review"


class PandaDocDocumentsAPI(PandaDocPublicAPIBase):
    """
    Enhanced PandaDoc Documents API client with improved functionality.
    
    This class provides methods to interact with PandaDoc documents including
    creation, updates, status checking, sending, and downloading.
    """

    def create_document_from_template(
        self,
        template_id: str,
        name: str,
        recipients: List[Dict[str, Any]],
        metadata: Optional[Dict[str, Any]] = None,
        tags: Optional[List[str]] = None,
        folder_uuid: Optional[str] = None,
        content_placeholders: Optional[List[Dict[str, Any]]] = None,
        tokens: Optional[List[Dict[str, Any]]] = None,
        pricing: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Create a PandaDoc document from a template using the PandaDoc API.

        Args:
            template_id (str): The ID of the template to use
            name (str): Name of the document
            recipients (List[Dict[str, Any]]): List of recipient dictionaries with email and role
            metadata (Dict[str, Any], optional): Additional metadata for the document
            tags (List[str], optional): Tags to apply to the document
            folder_uuid (str, optional): UUID of the folder to create the document in
            content_placeholders (List[Dict[str, Any]], optional): List of content placeholders
            tokens (List[Dict[str, Any]], optional): List of tokens/variables for the document
            pricing (Dict[str, Any], optional): Pricing information for the document

        Returns:
            Dict[str, Any]: Response from the PandaDoc API containing document information

        Raises:
            requests.RequestException: If the API request fails
            ValueError: If required parameters are missing
        """
        if not template_id or not name or not recipients:
            raise ValueError("template_id, name, and recipients are required")

        # Prepare the request payload
        payload = {
            "name": name,
            "template_uuid": template_id,
            "recipients": recipients
        }

        # Add optional parameters if provided
        if metadata:
            payload["metadata"] = metadata
        if tags:
            payload["tags"] = tags
        if folder_uuid:
            payload["folder_uuid"] = folder_uuid
        if content_placeholders:
            payload["content_placeholders"] = content_placeholders
        if tokens:
            payload["tokens"] = tokens
        if pricing:
            payload["pricing"] = pricing

        return self._do_post("documents", payload)

    def create_document_from_pdf(
        self,
        pdf_file: Union[str, BinaryIO],
        name: str,
        recipients: List[Dict[str, Any]],
        metadata: Optional[Dict[str, Any]] = None,
        tags: Optional[List[str]] = None,
        folder_uuid: Optional[str] = None,
        tokens: Optional[List[Dict[str, Any]]] = None,
        pricing: Optional[Dict[str, Any]] = None,
        use_form_field_properties: Optional[bool] = None,
    ) -> Dict[str, Any]:
        """
        Create a PandaDoc document from a PDF file upload.

        Args:
            pdf_file (Union[str, BinaryIO]): PDF file path or file-like object
            name (str): Name of the document
            recipients (List[Dict[str, Any]]): List of recipient dictionaries
            metadata (Dict[str, Any], optional): Additional metadata for the document
            tags (List[str], optional): Tags to apply to the document
            folder_uuid (str, optional): UUID of the folder to create the document in
            tokens (List[Dict[str, Any]], optional): List of tokens/variables
            pricing (Dict[str, Any], optional): Pricing information for the document
            use_form_field_properties (bool, optional): Respect form field properties

        Returns:
            Dict[str, Any]: Response from the PandaDoc API containing document information
        """
        if not name or not recipients:
            raise ValueError("name and recipients are required")

        # Prepare the data payload
        data = {
            "name": name,
            "recipients": recipients
        }

        if metadata:
            data["metadata"] = metadata
        if tags:
            data["tags"] = tags
        if folder_uuid:
            data["folder_uuid"] = folder_uuid
        if tokens:
            data["tokens"] = tokens
        if pricing:
            data["pricing"] = pricing

        # Prepare query parameters
        params = {}
        if use_form_field_properties:
            params["use_form_field_properties"] = "true"

        # Handle file upload
        files = {"file": pdf_file}
        data_payload = {"data": data}

        return self._do_post("documents?upload", data_payload, files=files, params=params)

    def get_document_status(self, document_id: str) -> Dict[str, Any]:
        """
        Get the status of a PandaDoc document.

        Args:
            document_id (str): The ID of the document to check

        Returns:
            Dict[str, Any]: Response from the PandaDoc API containing document status

        Raises:
            ValueError: If document_id is not provided
        """
        if not document_id:
            raise ValueError("document_id is required")

        return self._do_get(f"documents/{document_id}")

    def get_document_details(self, document_id: str) -> Dict[str, Any]:
        """
        Get the content details of a PandaDoc document including texts, tables, and images.

        Args:
            document_id (str): The ID of the document to retrieve content for

        Returns:
            Dict[str, Any]: Document content details including texts, tables, images, and other content elements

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
        recipients: Optional[List[Dict[str, Any]]] = None,
        metadata: Optional[Dict[str, Any]] = None,
        tags: Optional[List[str]] = None,
        status: Optional[str] = None,
        texts: Optional[List[Dict[str, Any]]] = None,
        tables: Optional[List[Dict[str, Any]]] = None,
        images: Optional[List[Dict[str, Any]]] = None,
        tokens: Optional[List[Dict[str, Any]]] = None,
        pricing: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Update a PandaDoc document.

        Args:
            document_id (str): The ID of the document to update
            name (str, optional): New name for the document
            recipients (List[Dict[str, Any]], optional): Updated list of recipients
            metadata (Dict[str, Any], optional): Updated metadata for the document
            tags (List[str], optional): Updated tags for the document
            status (str, optional): New status for the document (draft, sent, etc.)
            texts (List[Dict[str, Any]], optional): Updated list of texts
            tables (List[Dict[str, Any]], optional): Updated list of tables
            images (List[Dict[str, Any]], optional): Updated list of images
            tokens (List[Dict[str, Any]], optional): Updated list of tokens/variables
            pricing (Dict[str, Any], optional): Updated pricing information

        Returns:
            Dict[str, Any]: Response from the PandaDoc API containing updated document information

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
        if tokens is not None:
            payload["tokens"] = tokens
        if pricing is not None:
            payload["pricing"] = pricing

        # If no fields to update, return current document info
        if not payload:
            return self.get_document_status(document_id)

        return self._do_patch(f"documents/{document_id}", payload)

    def send_document(
        self,
        document_id: str,
        message: Optional[str] = None,
        silent: Optional[bool] = None,
        selected_approvers: Optional[List[Dict[str, Any]]] = None,
    ) -> Dict[str, Any]:
        """
        Send a PandaDoc document to recipients.

        Args:
            document_id (str): The ID of the document to send
            message (str, optional): Custom message to include in the email
            silent (bool, optional): If True, suppresses email notifications
            selected_approvers (List[Dict[str, Any]], optional): Selected approvers for approval workflow

        Returns:
            Dict[str, Any]: Response from the PandaDoc API

        Raises:
            ValueError: If document_id is not provided
        """
        if not document_id:
            raise ValueError("document_id is required")

        payload = {}
        if message is not None:
            payload["message"] = message
        if silent is not None:
            payload["silent"] = silent
        if selected_approvers is not None:
            payload["selected_approvers"] = selected_approvers

        return self._do_post(f"documents/{document_id}/send", payload)

    def download_document(
        self,
        document_id: str,
        separate_files: Optional[bool] = None,
        protected: bool = False,
    ) -> bytes:
        """
        Download a PandaDoc document as PDF.

        Args:
            document_id (str): The ID of the document to download
            separate_files (bool, optional): If True, returns separate files
            protected (bool): If True, downloads protected version

        Returns:
            bytes: PDF document content

        Raises:
            ValueError: If document_id is not provided
        """
        if not document_id:
            raise ValueError("document_id is required")

        endpoint = f"documents/{document_id}/download"
        if protected:
            endpoint = f"documents/{document_id}/download-protected"

        params = {}
        if separate_files is not None:
            params["separate_files"] = str(separate_files).lower()

        return self._do_get(endpoint, params=params, return_content=True)

    def delete_document(self, document_id: str) -> Dict[str, Any]:
        """
        Delete a PandaDoc document.

        Args:
            document_id (str): The ID of the document to delete

        Returns:
            Dict[str, Any]: Response from the PandaDoc API

        Raises:
            ValueError: If document_id is not provided
        """
        if not document_id:
            raise ValueError("document_id is required")

        return self._do_delete(f"documents/{document_id}")

    def wait_for_document_status(
        self,
        document_id: str,
        target_status: Union[DocumentStatus, str],
        timeout: int = 300,
        poll_interval: int = 5,
    ) -> Dict[str, Any]:
        """
        Wait for a document to reach a specific status.

        Args:
            document_id (str): The ID of the document to monitor
            target_status (Union[DocumentStatus, str]): The status to wait for
            timeout (int): Maximum time to wait in seconds (default: 300)
            poll_interval (int): Time between status checks in seconds (default: 5)

        Returns:
            Dict[str, Any]: Final document status response

        Raises:
            TimeoutError: If the document doesn't reach the target status within timeout
            ValueError: If document_id is not provided
        """
        if not document_id:
            raise ValueError("document_id is required")

        import time
        start_time = time.time()

        while time.time() - start_time < timeout:
            status_response = self.get_document_status(document_id)
            current_status = status_response.get("status")

            if current_status == target_status:
                return status_response

            if current_status == DocumentStatus.ERROR.value:
                raise RuntimeError(f"Document {document_id} encountered an error")

            time.sleep(poll_interval)

        raise TimeoutError(
            f"Document {document_id} did not reach status {target_status} within {timeout} seconds"
        )

    def list_documents(
        self,
        count: Optional[int] = None,
        created_from: Optional[str] = None,
        created_to: Optional[str] = None,
        modified_from: Optional[str] = None,
        modified_to: Optional[str] = None,
        status: Optional[str] = None,
        status_ne: Optional[str] = None,
        tag: Optional[str] = None,
        folder_uuid: Optional[str] = None,
        q: Optional[str] = None,
        deleted: Optional[bool] = None,
        completed_from: Optional[str] = None,
        completed_to: Optional[str] = None,
        membership_id: Optional[str] = None,
        metadata: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        List documents with optional filtering.

        Args:
            count (int, optional): Number of documents to return
            created_from (str, optional): Filter by creation date from (ISO format)
            created_to (str, optional): Filter by creation date to (ISO format)
            modified_from (str, optional): Filter by modification date from (ISO format)
            modified_to (str, optional): Filter by modification date to (ISO format)
            status (str, optional): Filter by document status
            status_ne (str, optional): Filter by document status not equal to
            tag (str, optional): Filter by tag
            folder_uuid (str, optional): Filter by folder UUID
            q (str, optional): Search query
            deleted (bool, optional): Include deleted documents
            completed_from (str, optional): Filter by completion date from (ISO format)
            completed_to (str, optional): Filter by completion date to (ISO format)
            membership_id (str, optional): Filter by membership ID
            metadata (str, optional): Filter by metadata

        Returns:
            Dict[str, Any]: List of documents matching the criteria
        """
        params = {}
        
        if count is not None:
            params["count"] = count
        if created_from:
            params["created_from"] = created_from
        if created_to:
            params["created_to"] = created_to
        if modified_from:
            params["modified_from"] = modified_from
        if modified_to:
            params["modified_to"] = modified_to
        if status:
            params["status"] = status
        if status_ne:
            params["status__ne"] = status_ne
        if tag:
            params["tag"] = tag
        if folder_uuid:
            params["folder_uuid"] = folder_uuid
        if q:
            params["q"] = q
        if deleted is not None:
            params["deleted"] = str(deleted).lower()
        if completed_from:
            params["completed_from"] = completed_from
        if completed_to:
            params["completed_to"] = completed_to
        if membership_id:
            params["membership_id"] = membership_id
        if metadata:
            params["metadata"] = metadata

        return self._do_get("documents", params=params)

    def get_document_audit_trail(self, document_id: str) -> Dict[str, Any]:
        """
        Get the audit trail for a document (v2 API).

        Args:
            document_id (str): The ID of the document

        Returns:
            Dict[str, Any]: Audit trail information

        Raises:
            ValueError: If document_id is not provided
        """
        if not document_id:
            raise ValueError("document_id is required")

        return self._do_get(f"documents/{document_id}/audit-trail", version="v2")

    def get_document_settings(self, document_id: str) -> Dict[str, Any]:
        """
        Get document settings (v2 API).

        Args:
            document_id (str): The ID of the document

        Returns:
            Dict[str, Any]: Document settings

        Raises:
            ValueError: If document_id is not provided
        """
        if not document_id:
            raise ValueError("document_id is required")

        return self._do_get(f"documents/{document_id}/settings", version="v2")

    def update_document_settings(
        self,
        document_id: str,
        settings: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Update document settings (v2 API).

        Args:
            document_id (str): The ID of the document
            settings (Dict[str, Any]): Settings to update

        Returns:
            Dict[str, Any]: Updated document settings

        Raises:
            ValueError: If document_id is not provided
        """
        if not document_id:
            raise ValueError("document_id is required")

        return self._do_patch(f"documents/{document_id}/settings", settings, version="v2")
