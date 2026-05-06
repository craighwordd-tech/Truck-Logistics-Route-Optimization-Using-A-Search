import time

def simulate_path(path, visit_order, total_cost):
    print("\nTruck traveling...\n")
    for node in path:
        print(f"Truck is now at: {node}")
        time.sleep(1)

    print("\nDestination reached!")
    print("\nVisited Order:", visit_order)
    print("Optimal Path:", path)
    print("Total Cost:", total_cost)