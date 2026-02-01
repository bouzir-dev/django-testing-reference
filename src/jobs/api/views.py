# jobs/api/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from jobs.models import Job
from jobs.services.processor import JobProcessor
from jobs.services.external import DefaultExternalService

class JobCreateView(APIView):
    def post(self, request):
        job = Job.objects.create(payload=request.data)
        processor = JobProcessor(DefaultExternalService())
        processor.run(job)

        return Response(
            {"id": job.id, "status": job.status},
            status=status.HTTP_201_CREATED,
        )
