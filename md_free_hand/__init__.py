def classFactory(iface):
    from .free_hand_plugin import FreeHandPlugin
    return FreeHandPlugin(iface)
