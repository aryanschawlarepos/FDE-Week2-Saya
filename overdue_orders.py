
from datetime import date

def get_overdue_orders(orders, shipment_events, today):
    # Use a set to eliminate duplicate shipments
    shipped = {event["order_id"] for event in shipment_events}

    overdue = []

    for order in orders:
        if order["due_date"] < today and order["order_id"] not in shipped:
            overdue.append(order["order_id"])

    return overdue


today = date(2026, 6, 10)

# Test Case 1: Original dataset with duplicate shipments
orders = [
    {"order_id": "A101", "due_date": date(2026, 6, 8)},
    {"order_id": "A102", "due_date": date(2026, 6, 9)},
    {"order_id": "A103", "due_date": date(2026, 6, 10)},
    {"order_id": "A104", "due_date": date(2026, 6, 11)}
]

shipment_events = [
    {"order_id": "A101", "event_id": "S7"},
    {"order_id": "A101", "event_id": "S7"}
]

print("Test 1:", get_overdue_orders(orders, shipment_events, today))

# Test Case 2: Unshipped order due today
orders = [
    {"order_id": "B101", "due_date": date(2026, 6, 10)}
]

shipment_events = []

print("Test 2:", get_overdue_orders(orders, shipment_events, today))
