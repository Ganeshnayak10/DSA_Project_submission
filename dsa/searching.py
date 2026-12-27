def linear_search(records, query, fields=("name",)):
    """Linear search: scan records and return all substring matches."""
    q = str(query).strip().lower()
    found = []
    if not q: return found
    for record in records:
        if any(q in str(record.get(field, "")).lower() for field in fields):
            found.append(record)
    return found
