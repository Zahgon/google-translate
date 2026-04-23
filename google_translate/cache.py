#!/usr/bin/env python
# -*- coding: UTF-8 -*-

"""Module that contains the cache object."""

from __future__ import unicode_literals

import time
import logging

from .utils import (
    write_dict,
    get_dict
)


class Cache(object):

    """Store objects for a period of time.

    Cache like object that uses a dictionary to store multiple objects for a
    period of time. This cache can also be stored in a json file for later use.

    Examples:
        Simple use case::

            >>> from google_translate.cache import Cache

            >>> cache = Cache(100, 3600.0) # Store items for 1 hour
            >>> cache.add('key', 'value')
            >>> value = cache.get('key')

            >>> cache.store('mycache')     # Store our cache in 'mycache' file

            >>> new_cache = Cache(200, 300.0)
            >>> new_cache.load('mycache')  # Load items from 'mycache' file
            >>> new_cache.remove_old()     # Remove all the old items

    Attributes:
        _VALUE (int): Static number(index) that points to the value part of
            the cache item.

        _TIMESTAMP (int): Static number(index) that points to the timestamp
            part of the cache item.

    Args:
        max_size (int): Maximum number of items that the cache can store. The
            cache automatically removes the oldest item when it reaches
            the max_size.

        valid_period (float): Time in seconds that the cache items are valid.
            This value can be changed after the object initialization.

    """

    _VALUE = 0
    _TIMESTAMP = 1

    def __init__(self, max_size, valid_period):
        if not isinstance(max_size, int):
            raise TypeError(max_size)

        if not isinstance(valid_period, float):
            raise TypeError(valid_period)

        if max_size < 1:
            raise ValueError(max_size)

        if valid_period <= 0.0:
            raise ValueError(valid_period)

        self.logger = logging.getLogger(__name__ + "." + self.__class__.__name__)
        self._valid_period = valid_period
        self._max_size = max_size
        self._items = {}

        self.logger.debug("Cache initiated max_size: (%s), valid_period: (%s)", max_size, valid_period)

    @property
    def max_size(self):
        pass

    @property
    def valid_period(self):
        pass

    @valid_period.setter
    def valid_period(self, value):
        pass

    def has_space(self):
        """Returns True if the cache has not reached the max_size else False."""
        pass

    def has(self, key):
        """Returns True if the key is in the cache else False."""
        pass

    def get_oldest(self):
        """Returns the oldest key in the cache if one exists else None."""
        pass

    def add(self, key, obj):
        """Add new item to the cache.

        Adds the key-obj combination to the cache. If the cache reaches the
        max_size then the oldest item is automatically removed.

        Args:
            key (hashable type): Key under which the obj will be stored.

            obj (object): Object to store in the cache.

        """
        pass

    def get(self, key):
        """Get item from the cache.

        Returns the item corresponding to the given key if the given key exists
        else None. Note that if the timestamp of the item is old then it will
        return None even if the key exists.

        Args:
            key (hashable type): Key to search for.

        """
        pass

    def remove_old(self):
        """Remove old items from the cache.

        Removes all the items with invalid timestamp from the cache
        and returns the number of the items removed.

        """
        pass

    def store(self, filename):
        """Store the cache to the given filename.

        Returns:
            True on success else False.

        """
        pass

    def load(self, filename):
        """Load the cache content from the given filename.

        Returns:
            True on success else False.

        Note:
            The cache stops adding new items when it reaches the max_size.

        """
        self.logger.debug("Retrieving cache state from: %r", filename)

        loaded_items = get_dict(filename)

        if loaded_items is None:
            return False

        for key in loaded_items:
            if len(self._items) == self.max_size:
                self.logger.warning("Cache reached max size while loading content")
                break

            self._items[key] = loaded_items[key]

        return True

    def items(self):
        """Returns list with (key, [obj, timestamp]) pairs."""
        return self._items.items()

    def _valid_timestamp(self, key):
        """Returns True if the given key has a valid timestamp else False."""
        pass

    def __repr__(self):
        return "%s(%r)" % (self.__class__.__name__, self._items.items())

    def __len__(self):
        return len(self._items)
