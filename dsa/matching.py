from dsa.hash_table import HashTable


def build_category_index(records):
    """Build hash indexes for categories and all active found items."""
    index = HashTable()
    all_found = []

    for item in records:
        if item.get("report_type") == "found" and item.get("status") == "active":
            key = item.get("category", "").strip().lower()

            bucket = index.get(key, [])
            bucket.append(item)
            index.set(key, bucket)

            all_found.append(item)

    index.set("__all_found__", all_found)

    return index


def find_matches(lost_item, category_index):
    """Find and rank possible found items using names and categories."""

    if not lost_item or lost_item.get("report_type") != "lost":
        return []

    category = lost_item.get("category", "").strip().lower()

    # Search all active found items, not just the same category.
    candidates = category_index.get("__all_found__", [])

    lost_name = set(lost_item.get("name", "").lower().split())
    results = []

    for item in candidates:
        found_name = set(item.get("name", "").lower().split())

        common_words = lost_name & found_name
        same_category = (
            item.get("category", "").strip().lower() == category
        )

        reasons = []
        score = 0

        if common_words:
            reasons.append("similar item name")
            score += len(common_words) * 3

        if same_category:
            reasons.append("same category")
            score += 2

        if (
            item.get("location", "").strip().lower()
            == lost_item.get("location", "").strip().lower()
        ):
            reasons.append("same location")
            score += 1

        if item.get("date") == lost_item.get("date"):
            reasons.append("same date")
            score += 1

        # Only show candidates with meaningful similarities.
        if common_words or same_category:
            results.append({
                "item": item,
                "reasons": reasons,
                "score": score
            })

    results.sort(key=lambda result: result["score"], reverse=True)

    return results
