import logging
from django.core.management.base import BaseCommand
from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger
from django_apscheduler.jobstores import DjangoJobStore
from django_apscheduler.models import DjangoJobExecution
from reporting.cron import run_scheduled_reports

logger = logging.getLogger(__name__)

def my_job():
    run_scheduled_reports()

class Command(BaseCommand):
    help = "Runs APScheduler to handle scheduled reports."

    def handle(self, *args, **options):
        scheduler = BlockingScheduler()
        scheduler.add_jobstore(DjangoJobStore(), "default")
        
        # Run every 5 minutes
        scheduler.add_job(
            my_job,
            trigger=CronTrigger(minute="*/5"),
            id="run_scheduled_reports",
            max_instances=1,
            replace_existing=True,
        )
        logger.info("Added job: 'run_scheduled_reports'.")

        try:
            logger.info("Starting scheduler...")
            scheduler.start()
        except KeyboardInterrupt:
            logger.info("Stopping scheduler...")
            scheduler.shutdown()
            logger.info("Scheduler shut down successfully!")