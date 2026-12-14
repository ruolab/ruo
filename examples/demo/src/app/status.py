from ruo import View, useState

from components.StatusPanel import StatusList, StatusPreview, StatusViewer
from data.chats import STATUSES


def Status(params):
    """Status updates: list, preview, and the story overlay."""
    selected, setSelected = useState(STATUSES[0]["id"])
    viewing, setViewing = useState(None)
    current = next((status for status in STATUSES if status["id"] == selected), None)
    opened = next((status for status in STATUSES if status["id"] == viewing), None)

    def openStatus(statusId: str) -> None:
        setSelected(statusId)
        setViewing(statusId)

    return (
        <View className="wa-screen">
            <StatusList selectedId={selected} onSelect={openStatus} />
            <StatusPreview status={current} />
            {StatusViewer(opened, lambda: setViewing(None)) if opened else None}
        </View>
    )
