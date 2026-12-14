"""Sample data for the WhatsApp-style demo: chats, statuses and calls.

The module is the tiny in-memory store of the app: opening a chat clears its
unread badge and sending a message appends it to the conversation, so the
change is still there after navigating away and back.
"""

from __future__ import annotations

from datetime import datetime
from typing import Any

# The signed-in user.
ME: dict[str, Any] = {
    "name": "Aïcha Koné",
    "initials": "AK",
    "color": "#00a884",
    "phone": "+229 97 12 34 56",
    "about": "Disponible",
}

AVATAR_COLORS = {
    "famille": "#e57f3a",
    "awa": "#7d4cdb",
    "ruo": "#00a884",
    "moussa": "#1f7a8c",
    "support": "#5b6ee1",
    "laura": "#c94f7c",
    "papa": "#8a6d3b",
    "design": "#d94f70",
    "ibrahim": "#2e8b57",
    "whatsapp": "#25d366",
    "koffi": "#e0a526",
    "foot": "#3f7d3f",
}


def message(
    text: str,
    time: str,
    mine: bool = False,
    author: str | None = None,
    status: str = "",
    kind: str = "text",
    duration: str = "",
) -> dict[str, Any]:
    """One message. ``status`` is only meaningful for outgoing messages."""
    return {
        "text": text,
        "time": time,
        "mine": mine,
        "author": author,
        "status": status,
        "kind": kind,
        "duration": duration,
    }


CHATS: list[dict[str, Any]] = [
    {
        "id": "famille",
        "name": "Famille ❤️",
        "initials": "F",
        "color": AVATAR_COLORS["famille"],
        "group": True,
        "members": 5,
        "time": "12:45",
        "unread": 3,
        "muted": False,
        "presence": "5 membres",
        "messages": [
            message("Bonjour mes enfants, on mange chez moi dimanche ?", "10:02", author="Maman"),
            message("Oui ! Je ramène le dessert 😋", "10:05", author="Papa"),
            message("Parfait, je serai là vers 13h.", "10:06", mine=True, status="read"),
            message("N'oubliez pas le rendez-vous à 16h !", "12:45", author="Awa"),
        ],
    },
    {
        "id": "awa",
        "name": "Awa Diallo",
        "initials": "AD",
        "color": AVATAR_COLORS["awa"],
        "group": False,
        "members": 0,
        "time": "12:30",
        "unread": 1,
        "muted": False,
        "presence": "en ligne",
        "messages": [
            message("Salut ! Tu as pu regarder le contrat ?", "12:12"),
            message(
                "Oui, tout me semble bon. Le prix est bien celui qu'on avait validé.",
                "12:18",
                mine=True,
                status="read",
            ),
            message("Super 🙏 Je l'envoie au client cet après-midi.", "12:20"),
            message(
                "Je te fais confiance. Tiens-moi au courant !",
                "12:21",
                mine=True,
                status="delivered",
            ),
            message("", "12:28", kind="voice", duration="0:42"),
            message("Le contrat est signé ✅", "12:30"),
        ],
    },
    {
        "id": "ruo",
        "name": "Équipe Ruo",
        "initials": "R",
        "color": AVATAR_COLORS["ruo"],
        "group": True,
        "members": 8,
        "time": "11:58",
        "unread": 2,
        "muted": False,
        "presence": "8 membres",
        "messages": [
            message("Le build passe sur les deux backends.", "11:40", author="Yann"),
            message(
                "Super. Je regarde le rendu mobile cet après-midi.",
                "11:42",
                mine=True,
                status="read",
            ),
            message("j'ai poussé le fix du router", "11:58", author="Espoir"),
        ],
    },
    {
        "id": "moussa",
        "name": "Moussa Traoré",
        "initials": "MT",
        "color": AVATAR_COLORS["moussa"],
        "group": False,
        "members": 0,
        "time": "11:12",
        "unread": 0,
        "muted": False,
        "presence": "vu(e) il y a 5 min",
        "messages": [
            message("Merci pour le retour !", "11:05"),
            message("Avec plaisir 👍", "11:10", mine=True, status="read"),
            message("On se dit à la prochaine.", "11:12"),
        ],
    },
    {
        "id": "support",
        "name": "Support Client",
        "initials": "SC",
        "color": AVATAR_COLORS["support"],
        "group": False,
        "members": 0,
        "time": "10:40",
        "unread": 2,
        "muted": False,
        "presence": "Compte professionnel",
        "verified": True,
        "messages": [
            message("Bonjour, votre ticket #4821 a été résolu.", "10:35"),
            message("N'hésitez pas à nous répondre si besoin.", "10:40"),
        ],
    },
    {
        "id": "laura",
        "name": "Laura Mendès",
        "initials": "LM",
        "color": AVATAR_COLORS["laura"],
        "group": False,
        "members": 0,
        "time": "Hier",
        "unread": 0,
        "muted": False,
        "presence": "vu(e) hier à 19:02",
        "messages": [
            message("On se voit à 18h ?", "Hier"),
            message("Oui, au café près de la gare.", "Hier", mine=True, status="read"),
            message("Parfait à tout à l'heure !", "Hier"),
        ],
    },
    {
        "id": "papa",
        "name": "Papa",
        "initials": "P",
        "color": AVATAR_COLORS["papa"],
        "group": False,
        "members": 0,
        "time": "Hier",
        "unread": 1,
        "muted": False,
        "presence": "vu(e) il y a 1 h",
        "messages": [message("Appelle-moi quand tu peux.", "Hier")],
    },
    {
        "id": "design",
        "name": "Équipe Design",
        "initials": "D",
        "color": AVATAR_COLORS["design"],
        "group": True,
        "members": 4,
        "time": "Hier",
        "unread": 0,
        "muted": True,
        "presence": "4 membres",
        "messages": [
            message("Nouveau mockup dispo dans Figma.", "Hier", author="Nina"),
            message("J'adore la version sombre.", "Hier", author="Tom"),
            message("Je regarde ce soir.", "Hier", mine=True, status="read"),
        ],
    },
    {
        "id": "ibrahim",
        "name": "Ibrahim Sow",
        "initials": "IS",
        "color": AVATAR_COLORS["ibrahim"],
        "group": False,
        "members": 0,
        "time": "Lundi",
        "unread": 0,
        "muted": False,
        "presence": "vu(e) lundi à 17:30",
        "messages": [
            message("Bien reçu, à demain", "Lundi", mine=True, status="read"),
            message("À demain 👋", "Lundi"),
        ],
    },
    {
        "id": "whatsapp",
        "name": "WhatsApp",
        "initials": "W",
        "color": AVATAR_COLORS["whatsapp"],
        "group": False,
        "members": 0,
        "time": "Lundi",
        "unread": 0,
        "muted": False,
        "presence": "Compte officiel",
        "verified": True,
        "messages": [
            message(
                "Vérifiez votre appareil : une nouvelle connexion a été détectée.",
                "Lundi",
            ),
        ],
    },
    {
        "id": "koffi",
        "name": "Koffi N'Guessan",
        "initials": "KN",
        "color": AVATAR_COLORS["koffi"],
        "group": False,
        "members": 0,
        "time": "12/12",
        "unread": 0,
        "muted": False,
        "presence": "vu(e) 12/12",
        "messages": [message("😂😂😂", "12/12")],
    },
    {
        "id": "foot",
        "name": "Foot du dimanche",
        "initials": "F",
        "color": AVATAR_COLORS["foot"],
        "group": True,
        "members": 12,
        "time": "12/12",
        "unread": 0,
        "muted": True,
        "presence": "12 membres",
        "messages": [
            message("Match samedi 15h ?", "12/12", author="Sam"),
            message("Je suis là.", "12/12", mine=True, status="read"),
            message("Rendez-vous au stade.", "12/12", author="Sam"),
        ],
    },
]


def getChat(chatId: str | None) -> dict[str, Any] | None:
    """The conversation with *chatId*, or ``None``."""
    for chat in CHATS:
        if chat["id"] == chatId:
            return chat
    return None


def lastMessage(chat: dict[str, Any]) -> dict[str, Any]:
    """The latest message of a conversation."""
    messages = chat["messages"]
    return messages[-1] if messages else message("", "")


def previewOf(chat: dict[str, Any]) -> str:
    """The one-line preview shown in the chat list."""
    latest = lastMessage(chat)
    if latest["kind"] == "voice":
        text = "Message vocal"
    else:
        text = latest["text"]
    if latest["author"]:
        return f"{latest['author']} : {text}"
    if latest["mine"]:
        return f"Vous : {text}"
    return text


def markRead(chatId: str) -> None:
    """Clear the unread badge of a conversation."""
    chat = getChat(chatId)
    if chat is not None:
        chat["unread"] = 0


def addMessage(chatId: str, text: str) -> dict[str, Any] | None:
    """Append an outgoing message and update the list preview."""
    chat = getChat(chatId)
    if chat is None:
        return None
    sent = message(text, datetime.now().strftime("%H:%M"), mine=True, status="sent")
    chat["messages"].append(sent)
    chat["time"] = sent["time"]
    return sent


def unreadTotal() -> int:
    """Unread messages across every chat, for the mobile tab badge."""
    return sum(chat["unread"] for chat in CHATS)


STATUSES: list[dict[str, Any]] = [
    {
        "id": "awa",
        "name": "Awa Diallo",
        "initials": "AD",
        "color": AVATAR_COLORS["awa"],
        "time": "il y a 2 min",
        "seen": False,
        "text": "Le contrat est signé ✅",
    },
    {
        "id": "moussa",
        "name": "Moussa Traoré",
        "initials": "MT",
        "color": AVATAR_COLORS["moussa"],
        "time": "il y a 25 min",
        "seen": False,
        "text": "En route pour la réunion de 14h.",
    },
    {
        "id": "laura",
        "name": "Laura Mendès",
        "initials": "LM",
        "color": AVATAR_COLORS["laura"],
        "time": "il y a 1 h",
        "seen": True,
        "text": "Paris sous la pluie ☔",
    },
    {
        "id": "design",
        "name": "Équipe Design",
        "initials": "D",
        "color": AVATAR_COLORS["design"],
        "time": "il y a 3 h",
        "seen": True,
        "text": "Nouveau mockup : version claire et sombre.",
    },
    {
        "id": "ibrahim",
        "name": "Ibrahim Sow",
        "initials": "IS",
        "color": AVATAR_COLORS["ibrahim"],
        "time": "Aujourd'hui, 08:10",
        "seen": True,
        "text": "2 nouveaux statuts",
    },
]


CALLS: list[dict[str, Any]] = [
    {
        "id": "awa",
        "name": "Awa Diallo",
        "initials": "AD",
        "color": AVATAR_COLORS["awa"],
        "direction": "outgoing",
        "video": False,
        "time": "Aujourd'hui, 12:10",
        "duration": "12 min",
    },
    {
        "id": "moussa",
        "name": "Moussa Traoré",
        "initials": "MT",
        "color": AVATAR_COLORS["moussa"],
        "direction": "missed",
        "video": False,
        "time": "Aujourd'hui, 11:02",
        "duration": "",
    },
    {
        "id": "ruo",
        "name": "Équipe Ruo",
        "initials": "R",
        "color": AVATAR_COLORS["ruo"],
        "direction": "incoming",
        "video": True,
        "time": "Aujourd'hui, 09:40",
        "duration": "45 min",
    },
    {
        "id": "laura",
        "name": "Laura Mendès",
        "initials": "LM",
        "color": AVATAR_COLORS["laura"],
        "direction": "outgoing",
        "video": False,
        "time": "Hier, 18:20",
        "duration": "5 min",
    },
    {
        "id": "papa",
        "name": "Papa",
        "initials": "P",
        "color": AVATAR_COLORS["papa"],
        "direction": "missed",
        "video": False,
        "time": "Hier, 08:12",
        "duration": "",
    },
    {
        "id": "ibrahim",
        "name": "Ibrahim Sow",
        "initials": "IS",
        "color": AVATAR_COLORS["ibrahim"],
        "direction": "incoming",
        "video": False,
        "time": "Lundi, 16:04",
        "duration": "8 min",
    },
]
