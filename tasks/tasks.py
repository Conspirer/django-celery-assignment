import time

from celery import shared_task


@shared_task
def test_connection_task():

    print("Celery connection successful!")

    return "Connection working"


@shared_task
def long_running_task(duration):

    print(f"Task started for {duration} seconds")

    time.sleep(duration)

    print("Task completed")

    return f"Completed after {duration} seconds"