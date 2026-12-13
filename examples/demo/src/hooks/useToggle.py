from collections.abc import Callable

from ruo import useState


def useToggle(initial: bool = False) -> tuple[bool, Callable[[], None]]:
    # Boolean state with a toggle, for show/hide UI.
    value, setValue = useState(initial)

    def toggle() -> None:
        setValue(not value)

    return value, toggle
