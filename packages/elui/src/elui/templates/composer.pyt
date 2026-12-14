"""Chat composer, shadcn/coss-style."""

from collections.abc import Callable

from ruo import Element, View
from component.ui.button import Button
from component.ui.icons import Plus, Send
from component.ui.textarea import Textarea
from utils.cn import cn


def Composer(
    value: str = "",
    onChange: Callable[[str], None] | None = None,
    onSend: Callable[[], None] | None = None,
    onAttach: Callable[[], None] | None = None,
    placeholder: str = "Message...",
    disabled: bool = False,
    variant: str = "default",
    className: str = "",
) -> Element:
    """A growing input with attach and send actions."""
    canSend = bool(value.strip()) and not disabled
    return (
        <View
            className={cn(
                "flex flex-col gap-2 rounded-lg border border-border p-2",
                variant == "filled" and "bg-muted" or "bg-background",
                className,
            )}
        >
            <Textarea
                value={value}
                onChange={onChange}
                placeholder={placeholder}
                disabled={disabled}
                className="min-h-16 border-0 bg-transparent shadow-none"
            />
            <View className="flex flex-row items-center justify-end gap-1">
                <Button
                    variant="ghost"
                    size="icon-sm"
                    onPress={lambda: onAttach() if onAttach is not None else None}
                >
                    <Plus size={16} />
                </Button>
                <Button
                    size="icon-sm"
                    disabled={not canSend}
                    onPress={lambda: onSend() if onSend is not None and canSend else None}
                >
                    <Send size={16} />
                </Button>
            </View>
        </View>
    )
