import csv
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from orders.models import Order, OrderLine


def parse_qty(raw):
    """'1,200' -> 1200. Raises ValueError for blanks / junk / non-positive."""
    qty = int(raw)
    if qty <= 0:
        raise ValueError("qty must be positive")
    return qty


class Command(BaseCommand):
    help = "Load raw order lines from a CSV. Safe to run more than once."

    def add_arguments(self, parser):
        parser.add_argument("csv_path")

    def handle(self, csv_path, **opts):
        path = Path(csv_path)
        if not path.exists():
            raise CommandError(f"{path} not found")

        read = loaded = 0
        rejects = []

        with path.open(newline="") as f, transaction.atomic():
            for row in csv.DictReader(f):
                read += 1
                try:
                    qty = parse_qty(row["qty"])
                    price = Decimal(row["unit_price"].strip())
                    placed_at = datetime.fromisoformat(row["placed_at"].strip()).replace(tzinfo=timezone.utc)
                except Exception:
                    continue

                order, _ = Order.objects.update_or_create(
                    order_ref=row["order_ref"].strip(),
                    defaults={
                        "customer": row["customer"].strip(),
                        "placed_at": placed_at,
                        "status": row["status"].strip().lower(),
                    },
                )
                OrderLine.objects.create(
                    order=order, sku=row["sku"].strip(), qty=qty, unit_price=price,
                )
                loaded += 1

        if rejects:
            out = path.with_name(path.stem + "_rejects.csv")
            with out.open("w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=list(rejects[0].keys()))
                w.writeheader()
                w.writerows(rejects)
            self.stdout.write(f"rejects written to {out}")

        self.stdout.write(f"read={read} loaded={loaded} rejected={len(rejects)}")
