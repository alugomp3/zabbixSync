def get_secret(path):
    with open(path, "r") as f:
        return f.read().strip()