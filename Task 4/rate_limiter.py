from locust import FastHttpUser, task, between


class WebUser(FastHttpUser):
    wait_time = between(0.01, 0.05)

    @task
    def call_web_api(self):
        with self.client.get(
            "/api/",
            headers={"Client-Type": "web"},
            name="web /api/",
            catch_response=True,
        ) as response:
            if response.status_code in (200, 429):
                response.success()
            else:
                response.failure(f"Unexpected status for web: {response.status_code}")


class MobileUser(FastHttpUser):
    wait_time = between(0.01, 0.05)

    @task
    def call_mobile_api(self):
        with self.client.get(
            "/api/",
            headers={"Client-Type": "mobile"},
            name="mobile /api/",
            catch_response=True,
        ) as response:
            if response.status_code in (200, 429):
                response.success()
            else:
                response.failure(f"Unexpected status for mobile: {response.status_code}")