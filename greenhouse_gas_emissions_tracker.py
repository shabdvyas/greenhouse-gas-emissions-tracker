"""Greenhouse Gas Emissions Tracker - log activities and total CO2e.

Log everyday activities (driving, flights, electricity, cooking gas,
waste) with standard emission factors, then see totals by category and
your biggest source. Data lives in memory for the session.
No API, no internet needed.
"""

# activity -> (category, unit, kg CO2e per unit)
FACTORS = {
    "drive": ("Transport", "km", 0.17),
    "bus": ("Transport", "km", 0.10),
    "flight": ("Transport", "km", 0.15),
    "electricity": ("Energy", "kWh", 0.70),
    "lpg": ("Energy", "kg", 2.98),
    "waste": ("Waste", "kg", 0.45),
    "beef": ("Food", "kg", 27.0),
    "rice": ("Food", "kg", 4.0),
}


class EmissionsLog:
    def __init__(self):
        self.entries = []  # (activity, qty, kg)

    def add(self, activity, qty):
        category, unit, factor = FACTORS[activity]
        kg = round(qty * factor, 2)
        self.entries.append((activity, qty, kg))
        return kg

    def total(self):
        return round(sum(kg for _, _, kg in self.entries), 2)

    def by_category(self):
        totals = {}
        for activity, _, kg in self.entries:
            category = FACTORS[activity][0]
            totals[category] = round(totals.get(category, 0) + kg, 2)
        return totals

    def biggest(self):
        if not self.entries:
            return None
        activity, qty, kg = max(self.entries, key=lambda e: e[2])
        return activity, qty, kg

    def summary(self):
        if not self.entries:
            print("No activities logged yet.")
            return
        print(f"{'Activity':<14}{'Qty':>8}{'kg CO2e':>10}")
        print("-" * 34)
        for activity, qty, kg in self.entries:
            print(f"{activity:<14}{qty:>8}{kg:>10.2f}")
        print("-" * 34)
        print("By category:")
        for category, kg in sorted(self.by_category().items()):
            print(f"  {category:<12}{kg:>8.2f} kg")
        print(f"TOTAL: {self.total()} kg CO2e")
        big = self.biggest()
        print(f"Biggest single source: {big[0]} ({big[2]} kg)")


def demo():
    print("Greenhouse Gas Emissions Tracker (demo)")
    print("-" * 40)
    log = EmissionsLog()
    log.add("drive", 120)
    log.add("electricity", 45)
    log.add("flight", 500)
    log.add("beef", 1.5)
    log.add("waste", 10)
    log.summary()


def main():
    log = EmissionsLog()
    print("=== Greenhouse Gas Emissions Tracker ===")
    print("Activities:", ", ".join(sorted(FACTORS)))
    print("Commands: log <activity> <qty> | summary | quit")
    while True:
        cmd = input("> ").strip()
        if cmd in ("quit", "q", "exit"):
            break
        if cmd == "summary":
            log.summary()
        elif cmd.startswith("log "):
            parts = cmd.split()
            try:
                activity = parts[1]
                qty = float(parts[2])
                if activity not in FACTORS or qty < 0:
                    raise ValueError
                kg = log.add(activity, qty)
                print(f"Logged: {activity} {qty} -> {kg} kg CO2e.")
            except (IndexError, ValueError):
                print("Usage: log <activity> <qty>  e.g. log drive 50")
        else:
            print("Unknown command. Try: log, summary, quit")
    print(f"Session total: {log.total()} kg CO2e. Thanks for tracking!")


if __name__ == "__main__":
    import sys
    if "--demo" in sys.argv:
        demo()
    else:
        main()
