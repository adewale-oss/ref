from datetime import date

from django.http import JsonResponse

from library.models import Loan


def overdue(request):
    today = date.today()
    loans = Loan.objects.filter(returned__isnull=True, due__lt=today).select_related("book", "member").order_by("due")
    data = [
        {
            "member": loan.member.name,
            "book": loan.book.title,
            "due": loan.due.isoformat(),
            "fine": min((today - loan.due).days * 50, 2000),
        }
        for loan in loans
    ]
    return JsonResponse({"overdue": data})
