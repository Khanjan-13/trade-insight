def verify_token(token: str):
    if token != "secret-token":
        raise Exception("Invalid token")
