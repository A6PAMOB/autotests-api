import httpx

with httpx.Client() as client:
    credentials = {"email": "user@example.com", "password": "123456"}
    auth_response = client.post("http://localhost:8000/api/v1/authentication/login", json=credentials)
    auth_response.raise_for_status()

    authorization_header = {"Authorization": f"Bearer {auth_response.json()['token']['accessToken']}"}
    users_me_response = client.get("http://localhost:8000/api/v1/users/me", headers=authorization_header)
    users_me_response.raise_for_status()

    print(users_me_response.json())
    print(users_me_response.status_code)
