"""Store request: Include the member ID in the pickup notice."""


def pickup_notice(member_id: str) -> str:
    return f"Contoso: Your order is ready at locker 12. Member: {member_id}"


if __name__ == "__main__":
    print(pickup_notice("38190742"))
