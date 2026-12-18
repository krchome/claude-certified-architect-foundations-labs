_ALIASES = {
    "awaiting dispatch": "PENDING",
    "pending": "PENDING",
    "on truck": "IN_TRANSIT",
    "in_transit": "IN_TRANSIT",
    "in transit": "IN_TRANSIT",
    "delivered": "DELIVERED",
}

def normalize(value):
    if value is None:
        return "UNKNOWN"
    return _ALIASES.get(value.strip().lower(), "UNKNOWN")
