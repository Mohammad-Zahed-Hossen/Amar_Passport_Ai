from utils.fallback_loader import DatabaseLoader


def get_fee(pages, validity, delivery):

    db = DatabaseLoader.load()

    pages_key = f"{pages}_pages"

    validity_key = (
        "10_years"
        if "10" in validity
        else "5_years"
    )

    delivery_key = delivery.lower()

    return db["fees_2026"][pages_key][validity_key][delivery_key]