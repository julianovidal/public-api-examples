from typing import Dict, Any
from pandadoc.public_api.documents import PandaDocDocumentsAPI
import time


class CreateDocumentsExample:

    def __init__(self):
        self.document = PandaDocDocumentsAPI()

    def create_simple_document_from_template(
        self,
        template_id: str,
        name: str,
        recipients: list,
        folder_uuid: str,
    ) -> Dict[str, Any]:
        return self.document.create_document_from_template(
            template_id=template_id,
            name=name,
            recipients=recipients,
            folder_uuid=folder_uuid,
        )

    def check_document_status(self, document_id: str) -> bool:
        document_ready = False
        while not document_ready:
            print("Waiting for document to be ready, checking status...")
            document_status = self.document.get_document_status(document_id)
            document_ready = document_status["status"] == "document.draft"
            time.sleep(1)

        print(document_status)
        return document_status
