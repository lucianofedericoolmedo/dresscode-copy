import logging
import secrets
import time
import uuid

from locust import HttpUser, task


class WebsiteUser(HttpUser):
    @task
    def test_home_page(self):
        self.client.get("/")

    def on_start(self):
        # Generate a unique username with UUID + timestamp + random token
        unique_username = f"locust_{uuid.uuid4().hex[:8]}_{int(time.time() * 1000)}_{secrets.token_hex(4)}"
        self.user_data = {"username": unique_username, "password": "locust"}

        # Create a new user
        response = self.client.post("/api/users/register/", json=self.user_data)
        if response.status_code == 201:
            logging.info(f"User {unique_username} created successfully")
        else:
            logging.error(response.json())
            raise Exception("Cannot create user")

        # Perform authentication
        response = self.client.post("/auth-token/", json=self.user_data)
        if response.status_code == 200:
            # Save the token in the session
            self.client.headers["Authorization"] = "Token " + response.json()["token"]
            logging.info(f"User {unique_username} authenticated successfully")
        else:
            # Authentication failed, raise an exception
            logging.error(response.json())
            raise Exception("Failed to authenticate")

    def on_stop(self):
        # Delete the recently created user
        response = self.client.delete(f"/api/users/{self.user_data['username']}/")
        if response.status_code == 204:
            logging.info(f"User {self.user_data['username']} deleted successfully")
        else:
            logging.error(response.json())
            raise Exception("Cannot delete user")
