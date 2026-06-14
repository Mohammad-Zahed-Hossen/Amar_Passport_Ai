from utils.fallback_loader import DatabaseLoader


def get_required_documents(age, profession):

    db = DatabaseLoader.load()

    docs = []

    if age < 18:
        docs.extend(
            db["required_docs"]["minor_under_18"]
        )
    else:
        docs.extend(
            db["required_docs"]["adult"]
        )

    if profession.lower() == "government":
        docs.extend(
            db["required_docs"]["government_staff"]
        )

    return list(set(docs))