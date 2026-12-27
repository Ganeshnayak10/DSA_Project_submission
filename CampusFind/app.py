from flask import Flask, render_template, request, redirect, url_for, flash
from database import (
    init_db, get_items, get_item, add_item, update_item,
    update_item_status, delete_item, restore_item,
    add_claim, get_claims, update_claim
)
from dsa.linked_list import LinkedList
from dsa.hash_table import HashTable
from dsa.searching import linear_search
from dsa.sorting import bubble_sort, insertion_sort
from dsa.matching import build_category_index, find_matches
from dsa.queue_ds import Queue
from dsa.stack import Stack
import time

app = Flask(__name__)
app.secret_key = "campusfind-development-key"

claims_queue = Queue()
deleted_stack = Stack()


def active_items():
    linked = LinkedList()
    for item in get_items():
        linked.append(item)
    return linked.to_list()


def rebuild_claim_queue():
    global claims_queue
    claims_queue = Queue()
    for claim in get_claims(status="pending"):
        claims_queue.enqueue(claim)


@app.before_request
def prepare_app():
    init_db()
    rebuild_claim_queue()


def form_item_data():
    return {
        "name": request.form.get("name", "").strip(),
        "category": request.form.get("category", "").strip(),
        "description": request.form.get("description", "").strip(),
        "location": request.form.get("location", "").strip(),
        "date": request.form.get("date", "").strip(),
        "report_type": request.form.get("report_type", "lost").strip().lower()
    }


def valid_item(data):
    return (
        all(data.get(k) for k in
            ("name", "category", "description", "location", "date"))
        and data.get("report_type") in ("lost", "found")
    )


@app.route("/")
def index():
    items = active_items()
    return render_template(
        "index.html",
        items=items[:10],
        total=len(items),
        can_undo=not deleted_stack.is_empty()
    )


@app.route("/report", methods=["GET", "POST"])
def report():
    if request.method == "POST":
        data = form_item_data()
        if not valid_item(data):
            flash("Please complete all fields.")
            return render_template("report.html", item=data)
        add_item(data)
        flash("Your item report was saved.")
        return redirect(url_for("index"))
    return render_template("report.html", item={})


@app.route("/edit/<int:item_id>", methods=["GET", "POST"])
def edit(item_id):
    item = get_item(item_id)
    if not item:
        flash("Item record not found.")
        return redirect(url_for("index"))

    if request.method == "POST":
        data = form_item_data()
        if not valid_item(data):
            return render_template(
                "report.html", item={**item, **data}, editing=True
            )
        update_item(item_id, data)
        flash("Item record updated.")
        return redirect(url_for("index"))

    return render_template("report.html", item=item, editing=True)


@app.route("/search")
def search():
    query = request.args.get("q", "").strip()
    items = active_items()
    started = time.perf_counter()

    if query:
        linear_results = linear_search(
            items, query, fields=("name", "category")
        )

        id_index = HashTable()
        name_index = HashTable()

        for item in items:
            id_index.set(str(item["id"]), item)
            name_index.set(item["name"].strip().lower(), item)

        exact = id_index.get(query) or name_index.get(query.lower())
        results_by_id = {x["id"]: x for x in linear_results}

        if exact:
            results_by_id[exact["id"]] = exact

        results = list(results_by_id.values())
    else:
        results = items

    elapsed_ms = (time.perf_counter() - started) * 1000

    return render_template(
        "search.html", items=results, query=query, elapsed=elapsed_ms
    )


@app.route("/sort")
def sort_items():
    method = request.args.get("method", "insertion")
    key = request.args.get("key", "name")
    items = active_items()

    sorter = bubble_sort if method == "bubble" else insertion_sort
    started = time.perf_counter()
    sorted_items, comparisons = sorter(items, key)
    elapsed_ms = (time.perf_counter() - started) * 1000

    return render_template(
        "search.html",
        items=sorted_items,
        query="",
        elapsed=elapsed_ms,
        sort_method=method,
        comparisons=comparisons
    )


@app.route("/matches/<int:item_id>")
def matches(item_id):
    items = active_items()
    target = next((x for x in items if x["id"] == item_id), None)

    if target and target["report_type"] == "lost":
        category_index = build_category_index(items)
        results = find_matches(target, category_index)
    else:
        results = []

    return render_template(
        "matches.html", target=target, matches=results
    )


@app.route("/claim/<int:item_id>", methods=["POST"])
def claim(item_id):
    item = get_item(item_id)
    claimant = request.form.get("claimant", "").strip()

    if not item or item["report_type"] != "found" or not claimant:
        flash("Claims can be submitted for found items. Enter your name.")
        return redirect(url_for("index"))

    add_claim(item_id, claimant)
    flash("Claim submitted. A reviewer must verify ownership.")
    return redirect(url_for("review"))


@app.route("/review", methods=["GET", "POST"])
def review():
    processed = None

    if request.method == "POST":
        rebuild_claim_queue()

        if not claims_queue.is_empty():
            next_claim = claims_queue.dequeue()
            decision = request.form.get("decision", "reject")

            if decision not in ("approve", "reject"):
                decision = "reject"

            update_claim(next_claim["id"], decision)

            if decision == "approve":
                update_item_status(next_claim["item_id"], "returned")

            processed = {
                "claim": next_claim,
                "decision": decision
            }
        else:
            flash("There are no pending claims.")

    return render_template(
        "review.html",
        pending=get_claims(status="pending"),
        processed=processed
    )


@app.route("/delete/<int:item_id>", methods=["POST"])
def remove_item(item_id):
    item = get_item(item_id)

    if item and item["status"] != "deleted":
        deleted_stack.push(item)
        delete_item(item_id)
        flash("Item deleted. You can undo this action.")

    return redirect(url_for("index"))


@app.route("/undo", methods=["POST"])
def undo():
    if deleted_stack.is_empty():
        flash("No deleted record available to restore.")
    else:
        item = deleted_stack.pop()
        restore_item(item)
        flash("Restored: " + item["name"])

    return redirect(url_for("index"))


@app.route("/performance")
def performance():
    rows = []

    for size in (50, 100, 500):
        sample = [
            {
                "id": i,
                "name": f"Campus item {((i * 37) % size):04d}",
                "category": ("Electronics", "Books", "Stationery")[i % 3],
                "date": f"2026-{(i % 12)+1:02d}-{(i % 27)+1:02d}"
            }
            for i in range(size)
        ]

        row = {"size": size, "search": {}, "sort": {}}
        target = sample[-1]["name"]

        start = time.perf_counter()
        linear_search(sample, target, fields=("name",))
        row["search"]["linear_ms"] = (
            time.perf_counter() - start
        ) * 1000

        index = HashTable()
        start = time.perf_counter()

        for item in sample:
            index.set(item["name"].lower(), item)

        index.get(target.lower())
        row["search"]["hash_ms"] = (
            time.perf_counter() - start
        ) * 1000

        for label, fn in (
            ("Bubble Sort", bubble_sort),
            ("Insertion Sort", insertion_sort)
        ):
            start = time.perf_counter()
            _, comparisons = fn(sample, "name")

            row["sort"][label] = {
                "ms": (time.perf_counter() - start) * 1000,
                "comparisons": comparisons
            }

        rows.append(row)

    return render_template("performance.html", rows=rows)


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
