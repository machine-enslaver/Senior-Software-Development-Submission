class LogisTower:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(LogisTower, cls).__new__(cls)
        return cls._instance

    def dispatch(self, command):
        return command()


class StorageUnit:
    def __init__(self, id, weight, priority):
        self.id = id
        self.weight = weight
        self.priority = priority


class StorageBin:
    def __init__(self, id, capacity):
        self.id = id
        self.capacity = capacity
        self.current_load = 0
        self.items = []

    def can_store(self, w):
        return self.current_load + w <= self.capacity

    def store(self, item):
        self.items.append(item)
        self.current_load += item.weight

    def __repr__(self):
        return f"Bin {self.id}: {self.current_load}/{self.capacity}"


class Selector:
    def binary_search_bin(self, bins, weight):
        low, high = 0, len(bins) - 1
        best = None

        while low <= high:
            mid = (low + high) // 2
            if bins[mid].can_store(weight):
                best = bins[mid]
                high = mid - 1
            else:
                low = mid + 1

        return best


class CargoLoader:
    def can_load(self, items, index, current_weight, max_limit):
        if current_weight > max_limit:
            return False
        if index == len(items):
            return True

        if self.can_load(items, index + 1, current_weight + items[index].weight, max_limit):
            return True

        return self.can_load(items, index + 1, current_weight, max_limit)

    def find_feasible_load(self, items, max_limit):
        items.sort(key=lambda x: x.weight, reverse=True)
        subset = []
        self._find_subset(items, 0, 0, max_limit, subset, [])
        return subset

    def _find_subset(self, items, idx, current_weight, max_limit, best, temp):
        if current_weight > max_limit:
            return
        if current_weight <= max_limit and len(temp) > len(best):
            best.clear()
            best.extend(temp)
        if idx == len(items):
            return

        temp.append(items[idx])
        self._find_subset(items, idx + 1, current_weight + items[idx].weight, max_limit, best, temp)
        temp.pop()
        self._find_subset(items, idx + 1, current_weight, max_limit, best, temp)


class Auditor:
    def audit_bins(self, bins):
        return [{"bin": b.id, "load": b.current_load, "cap": b.capacity, "items": [i.id for i in b.items]} for b in bins]


class Manifestor:
    def generate_manifest(self, stored_items):
        return [{"item_id": i.id, "weight": i.weight, "priority": i.priority} for i in stored_items]


if __name__ == "__main__":
    bins = [
        StorageBin("A", 50),
        StorageBin("B", 75),
        StorageBin("C", 100),
    ]

    items = [
        StorageUnit("X1", 10, 3),
        StorageUnit("X2", 20, 2),
        StorageUnit("X3", 40, 5),
        StorageUnit("X4", 15, 1),
    ]

    selector = Selector()
    loader = CargoLoader()
    auditor = Auditor()
    manifestor = Manifestor()
    tower = LogisTower()

    selected_bin = tower.dispatch(lambda: selector.binary_search_bin(bins, items[0].weight))
    if selected_bin:
        selected_bin.store(items[0])

    feasible_subset = loader.find_feasible_load(items, 50)

    audit_report = auditor.audit_bins(bins)
    manifest = manifestor.generate_manifest(items)

    print("Selected Bin:", selected_bin)
    print("Feasible Subset:", [i.id for i in feasible_subset])
    print("Audit Report:", audit_report)
    print("Manifest:", manifest)
