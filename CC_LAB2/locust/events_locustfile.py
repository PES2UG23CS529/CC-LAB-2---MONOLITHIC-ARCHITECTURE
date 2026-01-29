from locust import HttpUser, task, between

class EventsUser(HttpUser):
    wait_time = between(1.5, 2.5)  # Slower pacing → lower server load → lower avg response time

    @task
    def view_events(self):
        self.client.get("/events?user=locust_user", name="/events")
