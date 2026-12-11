import sys

def count_errors(path):
    count = 0
    with open(path) as f:
        for line in f:
            if "ERROR" in line:
                count += 1
    return count

if len(sys.argv) < 2:
    print("Usage: python3 py/count_errors_arg.py <logfile>")
    sys.exit(1)

path = sys.argv[1]
print(f"{path} has {count_errors(path)} errors")

