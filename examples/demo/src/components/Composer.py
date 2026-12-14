"""The message input row of a conversation."""

from __future__ import annotations

from collections.abc import Callable

from ruo import Input, View

from components.Icons import Icon


def Composer(
    draft: str,
    onChange: Callable[[str], None],
    onSend: Callable[[], None],
    onKeyDown: Callable[[object], None],
):
    """Emoji, attachment, the text field, camera and the send/mic button."""
    return (
        <View className="wa-composer">
            <View className="wa-composer-box">
                {Icon("emoji", size=22, color="#54656f")}
                {Icon("attach", size=22, color="#54656f")}
                <Input
                    className="wa-composer-input"
                    placeholder="Tapez un message"
                    value={draft}
                    onChange={onChange}
                    onKeyDown={onKeyDown}
                />
                {Icon("camera", size=22, color="#54656f")}
            </View>
            <View className="wa-send" onPress={onSend} role="button" accessibilityLabel="Envoyer">
                {Icon("send" if draft.strip() else "mic", size=20, color="#ffffff")}
            </View>
        </View>
    )
