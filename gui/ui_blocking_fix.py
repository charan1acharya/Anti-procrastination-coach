"""
Blocking Page UI Layout Fix - UI Only
This file contains layout improvements for the blocking page.
Only touches UI/layout code, no backend logic changes.
"""

from PyQt5 import QtWidgets, QtCore


def fix_blocking_tab_layout(tab_widget: QtWidgets.QTabWidget) -> None:
    """
    Fix the layout of blocking tabs for better visual organization.
    This only modifies UI layout, not any backend logic.
    
    Args:
        tab_widget: The QTabWidget from BlockingConfigPage
    """
    # Set proper tab widget properties for better layout
    tab_widget.setDocumentMode(False)
    tab_widget.setElideMode(QtCore.Qt.ElideRight)
    tab_widget.setUsesScrollButtons(True)


def improve_card_layout(card: QtWidgets.QFrame) -> None:
    """
    Improve card layout spacing and organization.
    UI-only function.
    
    Args:
        card: CardWidget QFrame
    """
    # Ensure proper margins and spacing
    layout = card.layout()
    if layout:
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(16)

