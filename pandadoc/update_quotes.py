from pandadoc.public_api.documents import PandaDocDocumentsAPI
from pandadoc.public_api.quotes import PandaDocQuotesAPI


def update_document_quotes(document_id: str):
    document = PandaDocDocumentsAPI()
    document_details = document.get_document_details(document_id)

    document_details_pricing_quotes = document_details["pricing"]["quotes"]

    for quote in document_details_pricing_quotes:
        quote_id = quote["id"]
        print("Quote ID: ", quote_id)
        sections = [
            {
                "name": "DINING ROOM",
                "items": [
                    {
                        "name": "Double Hung",
                        "description": "<p>Obscure (if chosen): Yes; Tempered (if chosen): Yes; Grids (if chosen): Yes; Screen: Full Flex; Sills (if chosen): White Marble; Installation Type Extension Jambs</p>",
                        "options": {
                            "qty_editable": False,
                            "selected": False,
                        },
                        "text_columns": {
                            "Interior Color": "White",
                            "Exterior Color": "White",
                            "Trim Color": "White",
                            "Glass Package": "Premium",
                        },
                    },
                    {
                        "name": "Picture Window",
                        "description": "<p>Obscure (if chosen): Yes; Tempered (if chosen): Yes; Grids (if chosen): Yes; Screen: Full Flex; Sills (if chosen): White Marble; Installation Type Extension Jambs</p>",
                        "options": {
                            "qty_editable": False,
                            "selected": False,
                        },
                        "text_columns": {
                            "Interior Color": "White",
                            "Exterior Color": "White",
                            "Trim Color": "White",
                            "Glass Package": "Premium",
                        },
                    },
                    {
                        "name": "Double Slider",
                        "description": "<p>Obscure (if chosen): Yes; Tempered (if chosen): Yes; Grids (if chosen): Yes; Screen: Full Flex; Sills (if chosen): White Marble; Installation Type Extension Jambs</p>",
                        "options": {
                            "qty_editable": False,
                            "selected": False,
                        },
                        "text_columns": {
                            "Interior Color": "White",
                            "Exterior Color": "White",
                            "Trim Color": "White",
                            "Glass Package": "Premium",
                        },
                    },
                ],
                "settings": {
                    "selection_type": "custom",
                    "optional": False,
                    "selected": False,
                    "data_merge_enabled": True,
                },
            }
        ]

        quotes = PandaDocQuotesAPI()

        print("Payload: ", sections)
        response = quotes.update_quote(
            document_id=document_id,
            quote_id=quote_id,
            sections=sections,
        )

        print(response)
