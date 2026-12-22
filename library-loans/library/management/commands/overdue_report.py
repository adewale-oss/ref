from datetime import date

from django.core.management.base import BaseCommand

from library.models import Loan


class Command(BaseCommand):
    help = "List overdue loans and their fines"

    def add_arguments(self, parser):
        parser.add_argument("--today", type=date.fromisoformat, default=None)

    def handle(self, *args, **options):
        today = options["today"] or date.today()
        loans = Loan.objects.filter(returned__isnull=True, due__lt=today).select_related("book", "member").order_by("due")
        total = 0
        for loan in loans:
            days = (today - loan.due).days
            fine = min(days * 50, 2000)
            total += fine
            self.stdout.write(f"{loan.member.name:<14} {loan.book.title:<28} due {loan.due}  {days:>3} days late  fine NGN {fine:>5,}")
        self.stdout.write(f"{len(loans)} overdue loans, NGN {total:,} in fines")
