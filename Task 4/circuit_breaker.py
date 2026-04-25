from locust import FastHttpUser, task, between
import time


class CircuitBreakerUser(FastHttpUser):
    wait_time = between(0.1, 0.3)

    @task(5)
    def trigger_errors(self):
        with self.client.get(
                "/logistics/error",
                name="logistics error",
                catch_response=True,
        ) as response:
            print(f"[ERROR PHASE] status={response.status_code}, body={response.text}")

            if response.status_code in (500, 502, 503, 504):
                response.success()
            elif response.status_code == 200 and '"status":"fallback"' in response.text:
                response.success()
            else:
                response.failure(
                    f"Expected 5xx or fallback during breaker trigger, got {response.status_code}"
                )

    @task(2)
    def check_fast_endpoint(self):
        with self.client.get(
                "/logistics/fast",
                name="logistics fast",
                catch_response=True,
        ) as response:
            print(f"[FAST CHECK] status={response.status_code}, body={response.text}")

            if response.status_code == 200:
                response.success()
            else:
                response.failure(
                    f"Unexpected status during fast check: {response.status_code}"
                )

    @task(1)
    def recovery_check(self):
        time.sleep(1)
        with self.client.get(
                "/logistics/fast",
                name="logistics recovery",
                catch_response=True,
        ) as response:
            print(f"[RECOVERY CHECK] status={response.status_code}, body={response.text}")

            if response.status_code == 200:
                response.success()
            else:
                response.failure(
                    f"Unexpected status during recovery check: {response.status_code}"
                )