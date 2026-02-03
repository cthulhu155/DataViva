"""
Internationalization system for DataViva.
"""

from .translations import get_text, TRANSLATIONS
from .language_manager import (
    get_language,
    set_language,
    add_language_observer,
    remove_language_observer
)


def _(key):
    """
    Shortcut to get translated text in current language.
    
    Args:
        key: Translation key
    
    Returns:
        Translated text
    """
    return get_text(key, get_language())


__all__ = [
    'get_text',
    'get_language',
    'set_language',
    'add_language_observer',
    'remove_language_observer',
    '_',
    'TRANSLATIONS'
]
