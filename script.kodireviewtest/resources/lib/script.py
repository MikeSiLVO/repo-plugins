"""Script test add-on for the kodi-review add-on check."""

import xbmcaddon
import xbmcgui

ADDON = xbmcaddon.Addon()


def main():
    """Show one notification."""
    xbmcgui.Dialog().notification(ADDON.getAddonInfo("name"), ADDON.getLocalizedString(32000))
