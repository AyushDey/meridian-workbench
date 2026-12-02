
from meridian_workbench.rules import needs_attention, days_overdue
from datetime import date

BATCH_DATE = date(2025, 3, 10)


def run_checks():
    closed = {"order_status": "DELIVERED", "promised_date": "2025-03-06"}
    cancelled = {"order_status": "CANCELLED", "promised_date": "2025-03-05"}
    late = {"order_status": "SHIPPED", "promised_date": "2025-03-07"}
    early = {"order_status": "SHIPPED", "promised_date": "2025-03-12"}

    assert needs_attention(closed, BATCH_DATE) == (False, 'CLOSED')
    assert needs_attention(cancelled, BATCH_DATE) == (False, 'CLOSED')
    assert needs_attention(late, BATCH_DATE) == (True, 'OVERDUE_NOT_CLOSED')
    assert needs_attention(early, BATCH_DATE) == (False, 'ON_TIME')
    assert days_overdue("2025-03-08", BATCH_DATE) == 2

    print("All checks passed")
if __name__ == '__main__':
    run_checks()
