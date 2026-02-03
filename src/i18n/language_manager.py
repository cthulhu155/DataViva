"""
Language manager for the application.
"""

import json
import os
from pathlib import Path


class LanguageManager:
    """Manages current application language."""
    
    _instance = None
    _current_language = 'es'
    _config_file = Path.home() / '.dataviva' / 'config.json'
    _observers = []
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._load_language()
        return cls._instance
    
    def _load_language(self):
        """Loads saved language from config file."""
        try:
            if self._config_file.exists():
                with open(self._config_file, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    self._current_language = config.get('language', 'es')
        except Exception as e:
            print(f"Error loading language config: {e}")
            self._current_language = 'es'
    
    def _save_language(self):
        """Saves current language to config file."""
        try:
            self._config_file.parent.mkdir(parents=True, exist_ok=True)
            config = {'language': self._current_language}
            with open(self._config_file, 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=2)
        except Exception as e:
            print(f"Error saving language config: {e}")
    
    def get_language(self):
        """Returns current language."""
        return self._current_language
    
    def set_language(self, language):
        """
        Sets current language.
        
        Args:
            language: Language code ('es' or 'en')
        """
        if language in ['es', 'en']:
            self._current_language = language
            self._save_language()
            self._notify_observers()
    
    def add_observer(self, callback):
        """
        Adds an observer notified on language change.
        
        Args:
            callback: Function to call when language changes
        """
        if callback not in self._observers:
            self._observers.append(callback)
    
    def remove_observer(self, callback):
        """Removes an observer."""
        if callback in self._observers:
            self._observers.remove(callback)
    
    def _notify_observers(self):
        """Notifies all observers of language change."""
        for callback in self._observers:
            try:
                callback(self._current_language)
            except Exception as e:
                print(f"Error notifying observer: {e}")


# Global instance
_manager = LanguageManager()


def get_language():
    """Returns current language."""
    return _manager.get_language()


def set_language(language):
    """Sets current language."""
    _manager.set_language(language)


def add_language_observer(callback):
    """Adds a language change observer."""
    _manager.add_observer(callback)


def remove_language_observer(callback):
    """Removes a language change observer."""
    _manager.remove_observer(callback)
