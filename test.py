def dummy_print(*args, sep=" ", end="\n", **kwargs):
    """A dummy print function that formats and outputs text."""
    message = sep.join(str(arg) for arg in args)
    print(f"[DUMMY] {message}", end=end)

# Example usage
dummy_print("Hello, World!")
dummy_print("Status:", "OK", 200, sep=" | ")
print("hello dumy")
