from pandadoc.public_api.content_library_items import PandaDocContentLibraryItemsAPI
from pandadoc.public_api.documents import PandaDocDocumentsAPI


class AppendCLIsExample:
    def __init__(self):
        self.content_library_item = PandaDocContentLibraryItemsAPI()
        self.document = PandaDocDocumentsAPI()

    def append_appendix_image(
        self,
        content_library_item_id: str,
        document_id: str,
        appendix_name: str,
        appendix_image_name: str,
        appendix_image_urls: list[str],
    ):

        document_updated = self.content_library_item.append_content_library_item(
            document_id=document_id,
            content_library_item_id=content_library_item_id,
            pages=[
                {
                    "index": 0,
                    "name": appendix_name,
                },
            ],
        )
        print(document_updated)
        texts_block_id = document_updated["block_mapping"]["texts"]
        images_block_id = document_updated["block_mapping"]["images"]

        for text_block in texts_block_id:
            text_block_name = text_block["new_name"]
            self.document.update_document(
                document_id=document_id,
                texts=[{"name": text_block_name, "data": appendix_image_name}],
            )

        for image_block in images_block_id:
            image_block_name = image_block["new_name"]
            self.document.update_document(
                document_id=document_id,
                images=[{"name": image_block_name, "urls": appendix_image_urls}],
            )
