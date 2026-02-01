from django.db import models

class JobStatus(models.TextChoices):
    PENDING = "PENDING"
    PROCESSING = "PROCESSING"
    FAILED = "FAILED"
    COMPLETED = "COMPLETED"


# jobs/models.py
class Job(models.Model):
    status = models.CharField(
        max_length=20,
        choices=JobStatus.choices,
        default=JobStatus.PENDING,
    )
    retries = models.PositiveIntegerField(default=0)
    payload = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def mark_processing(self):
        self.status = JobStatus.PROCESSING
        self.save(update_fields=["status", "updated_at"])

    def mark_failed(self):
        self.status = JobStatus.FAILED
        self.save(update_fields=["status", "updated_at"])

    def mark_completed(self):
        self.status = JobStatus.COMPLETED
        self.save(update_fields=["status", "updated_at"])

