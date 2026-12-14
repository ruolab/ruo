"""The responsive shell: desktop rail, mobile header, then the screen."""

from __future__ import annotations

from ruo import View, useRouter

from components.MobileHeader import MobileHeader
from components.NavRail import NavRail


def AppShell(children=()):
    """Wide screens get the rail; narrow screens get the tab header."""
    router = useRouter()
    inChat = router.pathname.startswith("/chat/")
    return (
        <View className="wa-app">
            <View className="wa-shell">
                <NavRail />
                <View className="wa-main">
                    {None if inChat else <MobileHeader />}
                    {children}
                </View>
            </View>
        </View>
    )
