import httpx

from tools.fakers import get_random_email

with httpx.Client() as client:
    create_user_payload = {
        "email": get_random_email(),
        "password": "string",
        "lastName": "string",
        "firstName": "string",
        "middleName": "string",
    }
    create_user_response = client.post("http://localhost:8000/api/v1/users", json=create_user_payload)
    create_user_response.raise_for_status()
    create_user_response_data = create_user_response.json()
    print("Create user data:", create_user_response_data)

    login_payload = {"email": create_user_payload["email"], "password": create_user_payload["password"]}
    login_response = client.post("http://localhost:8000/api/v1/authentication/login", json=login_payload)
    login_response.raise_for_status()
    login_response_data = login_response.json()
    print("Login data:", login_response_data)

    auth_header = {"Authorization": f"Bearer {login_response_data['token']['accessToken']}"}
    change_user_info = {
        "email": get_random_email(),
        "lastName": "string1",
        "firstName": "string1",
        "middleName": "string1",
    }
    change_response = client.patch(
        f"http://localhost:8000/api/v1/users/{create_user_response_data['user']['id']}",
        json=change_user_info,
        headers=auth_header,
    )
    change_response.raise_for_status()
    change_response_data = change_response.json()
    print("Changed user info:", change_response_data)
