from typing import Dict, Any
from pandadoc.public_api.documents import PandaDocDocumentsAPI


class UpdateDocumentTableExample:
    def __init__(self):
        self.document = PandaDocDocumentsAPI()

    def update_document_table(self, document_id: str, **kwargs):
        return self.document.update_document(document_id, **kwargs)
