import sys

if __name__ == "__main__":
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")
    total_argv = len(sys.argv)
    if total_argv < 2:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {total_argv - 1}")
        i = 1
        while i < total_argv:
            print(f"Argument {i}: {sys.argv[i]}")
            i += 1
    print(f"Total arguments: {total_argv}")
