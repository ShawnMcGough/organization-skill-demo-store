def pickup_notice(member_id: str) -> str:
    return f"Your order is ready at the Willow Street pickup desk. Member: {member_id}."


if __name__ == "__main__":
    print(pickup_notice("38190742"))
