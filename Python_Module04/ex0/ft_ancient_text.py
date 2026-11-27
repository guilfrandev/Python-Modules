import sys

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: ft_ancient_text.py <file>")
    else:
        print("=== Cyber Archives Recovery ===")
        try:
            print(f"Accessing file '{sys.argv[1]}'")
            file = open(sys.argv[1])
            file_content = file.read()
            print(f"─ ─ ─\n\n{file_content}\n\n─ ─ ─")
            file.close()
            print(f"File '{sys.argv[1]}' closed.")
        except OSError as error:
            print(f"Error opening file {sys.argv[1]}: {error}")
