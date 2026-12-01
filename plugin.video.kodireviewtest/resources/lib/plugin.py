"""Test listing for the kodi-review add-on check."""

import sys
from urllib.parse import urlencode

import xbmc
import xbmcaddon
import xbmcgui
import xbmcplugin

ADDON = xbmcaddon.Addon()


def main():
    """List one folder."""
    handle = int(sys.argv[1])
    item = xbmcgui.ListItem(ADDON.getLocalizedString(30000), offscreen=True)
    item.setArt({"icon": "DefaultFolder.png"})
    url = f"{sys.argv[0]}?{urlencode({'action': 'list'})}"
    xbmcplugin.addDirectoryItem(handle, url, item, isFolder=True)
    xbmcplugin.endOfDirectory(handle)
    xbmc.log("kodireviewtest: listed the root", xbmc.LOGDEBUG)
