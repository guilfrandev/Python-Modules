import sys

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: ft_ancient_text.py <file>")
    else:
        print("=== Cyber Archives Recovery & Preservation ===")
        try:
            print(f"Accessing file '{sys.argv[1]}'")
            file = open(sys.argv[1], "r")
            file_content = file.read()
            print(f"─ ─ ─\n\n{file_content}\n\n─ ─ ─")
            file.close()
            print(f"File '{sys.argv[1]}' closed.\n")
            print("Transform data:")
            new_file = file_content.replace("\n", "#\n") + "#"
            print(f"─ ─ ─\n\n{new_file}\n\n─ ─ ─")
            sys.stdout.write("Enter new file name (or empty): ")
            sys.stdout.flush()
            name_file = sys.stdin.readline()
            name_file = name_file[:-1]
            if not name_file:
                print("Not saving data.")
            else:
                try:
                    print(f"Saving data to '{name_file}'")
                    output = open(name_file, "w")
                    output.write(new_file)
                    output.close()
                    print(f"Data saved in file '{name_file}'")
                except OSError as error:
                    print(f"[STDERR] Error opening file "
                          f"{sys.argv[1]}: {error}", file=sys.stderr)
                    print("Data not saved.")
        except OSError as error:
            print(f"[STDERR] Error opening file {sys.argv[1]}: {error}",
                  file=sys.stderr)
