from django.core.management.base import BaseCommand
from subscriptions.models import Subscription
from django.utils import timezone

class Command(BaseCommand):
    help = 'Expires trial subscriptions that have passed their end date.'

    def handle(self, *args, **options):
        now = timezone.now()
        expired_trials = Subscription.objects.filter(
            plan='trial',
            active=True,
            end_date__lte=now
        )
        count = expired_trials.update(active=False)
        self.stdout.write(self.style.SUCCESS(f'Successfully expired {count} trial subscriptions.'))
