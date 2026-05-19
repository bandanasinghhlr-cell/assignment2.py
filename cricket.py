total_runs=0
for i in range(1, 6):
    runs = int(input(f"Enter runs scored by Player {i}: "))
    total_runs+=runs
average_runs = total_runs / 5

print("\n--- Cricket Match Stats ---")
print("Total Runs Scored:", total_runs)
print("Average Runs:", average_runs)