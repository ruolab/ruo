"""Input OTP primitive, shadcn-style."""

from collections.abc import Callable

from ruo import Element, View
from component.ui.input import Input
from utils.cn import cn


OTP_SIZES = {
    "sm": "h-8 w-8 text-xs",
    "default": "h-9 w-9 text-sm",
    "lg": "h-11 w-11 text-base",
}


def InputOTP(
    length: int = 6,
    value: str = "",
    onChange: Callable[[str], None] | None = None,
    variant: str = "default",
    size: str = "default",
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
                onChange={lambda text, i=index: update(text, i)}
                variant={variant}
                className={cn(OTP_SIZES.get(size, OTP_SIZES["default"]), "px-0 text-center")}
            />
        )
    return <View className={cn("flex flex-row gap-2", className)}>{slots}</View>
