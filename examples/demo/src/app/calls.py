from ruo import View, useState

from components.CallsPanel import CallDetail, CallsList
from data.chats import CALLS


def Calls(params):
    """Recent calls, with the details of the selected one."""
    selected, setSelected = useState(CALLS[0]["id"])
    current = next((call for call in CALLS if call["id"] == selected), None)
    return (
        <View className="wa-screen">
            <CallsList selectedId={selected} onSelect={setSelected} />
            <CallDetail call={current} />
        </View>
    )
