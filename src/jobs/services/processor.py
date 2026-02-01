from jobs.models import Job, JobStatus
from jobs.services.external import ExternalService

MAX_RETRIES = 3

class JobProcessor:
    def __init__(self, external_service: ExternalService):
        self.external = external_service

    def run(self, job: Job):
        if job.status != JobStatus.PENDING:
            return

        job.mark_processing()

        try:
            self.external.execute(job.payload)
            job.mark_completed()
        except Exception:
            job.retries += 1
            if job.retries >= MAX_RETRIES:
                job.mark_failed()
            else:
                job.status = JobStatus.PENDING
                job.save(update_fields=["status", "retries", "updated_at"])
