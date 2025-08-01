# reporting/cron.py
from datetime import timedelta
from django.utils import timezone
from .models import ReportSchedule
from reporting.views import ReportTemplateViewSet
from django.http import HttpRequest
from rest_framework.request import Request

def calculate_next_run(frequency):
    now = timezone.now()
    if frequency == 'daily':
        return now + timedelta(days=1)
    elif frequency == 'weekly':
        return now + timedelta(weeks=1)
    elif frequency == 'monthly':
        # This is a simplification; in production, use a library like dateutil
        return now.replace(month=now.month+1)
    elif frequency == 'quarterly':
        return now.replace(month=now.month+3)
    return now

def run_scheduled_reports():
    now = timezone.now()
    schedules = ReportSchedule.objects.filter(
        next_run__lte=now,
        is_active=True
    )
    
    for schedule in schedules:
        # Create a mock request for the view
        request = HttpRequest()
        request.user = schedule.created_by
        drf_request = Request(request)
        
        view = ReportTemplateViewSet()
        view.request = drf_request
        view.format_kwarg = None
        
        # Call the generate_report action
        response = view.generate_report(drf_request, pk=schedule.report_template.id)
        
        if response.status_code == 200:
            # Update schedule
            schedule.last_run = now
            schedule.next_run = calculate_next_run(schedule.frequency)
            schedule.save()
            
            # Email report to recipients
            send_report_email(schedule, response.data)
        else:
            print(f"Failed to generate report for schedule: {schedule.name}")

def send_report_email(schedule, report_data):
    # This is a placeholder - implement your email sending logic
    print(f"Would send report to {schedule.recipients}")
    print(f"Report URL: {report_data.get('file_url')}")