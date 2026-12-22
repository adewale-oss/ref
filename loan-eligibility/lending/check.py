def check(a):
    """Return (approved, reason) for one loan applicant."""
    if 21 <= a["age"] <= 60:
        if a["bvn_verified"]:
            if a["monthly_income"] >= 80000:
                if a["existing_debt"] <= a["monthly_income"] * 0.4:
                    if a["requested"] <= a["monthly_income"] * 6:
                        return True, "approved"
                    else:
                        return False, "amount above 6 months' income"
                else:
                    return False, "existing repayments above 40% of income"
            else:
                return False, "income below NGN 80,000"
        else:
            return False, "BVN not verified"
    else:
        return False, "age outside 21-60"
