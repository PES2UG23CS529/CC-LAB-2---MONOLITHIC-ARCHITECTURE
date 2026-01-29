from locust import HttpUser, task, constant

class MyEventsUser(HttpUser):
    wait_time = constant(1.5)  # Smooth, low-pressure traffic

    @task
    def view_my_events(self):
        self.client.get("/my-events?user=locust_user", name="/my-events")
