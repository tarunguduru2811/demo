import requests

def sync_users(user_ids: list[int]):
    results = []
    for uid in user_ids:
        results.append(requests.get(f"https://api.example.com/users/{uid}").json())
    return results
