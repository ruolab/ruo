"""Input OTP primitive, shadcn-style."""

from collections.abc import Callable

from ruo import Element, Input, View
from utils.cn import cn


def InputOTP(
    length: int = 6,
    value: str = "",
    onChange: Callable[[str], None] | None = None,
    className: str = "",
) -> Element:
    """A one-time-password field made of single-character slots."""
    slots: list[Element] = []
    chars = value.ljust(length)

    def update(text: str, index: int) -> None:
        if onChange is None:
            return
        nextChars = list(chars)
        nextChars[index] = (text or " ")[-1]
        onChange("".join(nextChars).replace(" ", "").rstrip())

    for index in range(length):
        slots.append(
            <Input
                key={index}
                value={chars[index].strip()}
                maxLength={1}
                onChange={lambda text, i=index: update(text, i)}
                className="h-9 w-9 text-center"
            />
        )
    return <View className={cn("flex flex-row gap-2", className)}>{slots}</View>
