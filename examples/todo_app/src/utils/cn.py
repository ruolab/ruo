def cn(*classes: str) -> str:
    # Join the class names that are set (the usual Tailwind helper).
    return " ".join(name for name in classes if name)
