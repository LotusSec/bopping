"""
BOPPING — Dox Assistant
Interactive form to organise and export gathered intel about a target.
For educational / legal OSINT purposes only.
"""

from core import ui, logger


FIELDS = [
    ("Full Name",        "full_name"),
    ("Username(s)",      "usernames"),
    ("Email(s)",         "emails"),
    ("Phone Number(s)",  "phones"),
    ("IP Address(es)",   "ips"),
    ("Country / City",   "location"),
    ("Social Profiles",  "socials"),
    ("Notes",            "notes"),
]


def run() -> None:
    ui.section_title("Dox Assistant")
    ui.print_info("Fill in the intel you've gathered. Leave blank to skip a field.")
    print()

    data: dict = {}
    for label, key in FIELDS:
        val = ui.ask(label)
        if val:
            data[key] = val

    if not data:
        ui.print_error("No data entered.")
        ui.pause()
        return

    print()
    ui.section_title("Summary")
    for label, key in FIELDS:
        if key in data:
            ui.print_result(label, data[key])

    save = ui.ask("\nSave to file? [y/N]").lower()
    if save == "y":
        path = logger.save_result("dox", data)
        ui.print_success(f"Saved → {path}")

    logger.log("DOX_ASSISTANT", f"fields={list(data.keys())}")
    ui.pause()
