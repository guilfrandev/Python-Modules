def secure_archive(
    action: str,
    name: str,
    message: str,
) -> tuple[bool, str]:
    try:
        if action == "r":
            with open(name, "r") as file:
                content = file.read()
                return (True, f"{content}")
        if action == "w":
            with open(name, "w") as file:
                file.write(message)
                return (True, f"{message}")
        return (False, "Invalid action")
    except OSError as error:
        return (False, f"{error}")


if __name__ == "__main__":
    print("=== Cyber Archives Security ===\n")
    print("Using 'secure_archive' to read from a nonexisting file:")
    print(f"{secure_archive('r', '/not/existing/file', '')}\n")
    print("Using 'secure_archive' to read from a inaccessible file:")
    print(f"{secure_archive('r', '/etc/shadow', '')}\n")
    print("Using 'secure_archive' to read from a regular file:")
    print(f"{secure_archive('r', 'ancient_fragment.txt', '')}\n")
    print("Using 'secure_archive' to write previous content to a new file:")
    result = secure_archive(
        'w',
        'ancient_fragment.txt',
        'Content successfully written to file',
    )
    print(f"{result}")
