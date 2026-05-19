MONTHLY_LIMIT = 300000


def limit_status(previous_spend, new_amount):
    total = previous_spend + new_amount
    return {"total": total, "over_limit": total > MONTHLY_LIMIT}
