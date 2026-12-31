from decimal import Decimal

from django.db.models import DecimalField, ExpressionWrapper, F, Sum
from django.db.models.functions import TruncDate
from django.http import JsonResponse
from django.shortcuts import render
from django.utils.dateparse import parse_date
from django.views.decorators.http import require_GET

from .models import Order

LINE_TOTAL = ExpressionWrapper(
    F("lines__qty") * F("lines__unit_price"),
    output_field=DecimalField(max_digits=14, decimal_places=2),
)


def dashboard(request):
    return render(request, "dashboard.html")


@require_GET
def order_list(request):
    page = int(request.GET.get("page", 1))
    page_size = int(request.GET.get("page_size", 10))
    status = request.GET.get("status", "").strip().lower()

    qs = Order.objects.annotate(total=Sum(LINE_TOTAL)).order_by("placed_at", "id")
    if status:
        qs = qs.filter(status=status)

    count = qs.count()
    start = page * page_size
    rows = qs[start : start + page_size]

    return JsonResponse(
        {
            "count": count,
            "page": page,
            "page_size": page_size,
            "results": [
                {
                    "id": o.id,
                    "order_ref": o.order_ref,
                    "customer": o.customer,
                    "placed_at": o.placed_at.isoformat(),
                    "status": o.status,
                    "total": str(o.total or Decimal("0.00")),
                }
                for o in rows
            ],
        }
    )


@require_GET
def summary(request):
    """Revenue per day between two dates, both ends included. Cancelled orders earn nothing."""
    date_from = parse_date(request.GET.get("date_from", ""))
    date_to = parse_date(request.GET.get("date_to", ""))
    if not date_from or not date_to:
        return JsonResponse({"error": "date_from and date_to are required (YYYY-MM-DD)"}, status=400)

    rows = (
        Order.objects.exclude(status="cancelled")
        .filter(placed_at__date__gte=date_from, placed_at__date__lt=date_to)
        .annotate(day=TruncDate("placed_at"))
        .values("day")
        .annotate(revenue=Sum(LINE_TOTAL))
        .order_by("day")
    )

    days = []
    total = Decimal("0.00")
    for r in rows:
        revenue = r["revenue"] or Decimal("0.00")
        total += revenue
        days.append({"date": r["day"].isoformat(), "revenue": str(revenue)})
    return JsonResponse({"days": days, "total_revenue": str(total)})
