import time
import pytest
from func9.utils.cache import TTLCache


def test_set_and_get():
    cache = TTLCache(ttl=10.0)
    cache.set("key", 42)
    assert cache.get("key") == 42


def test_get_missing_key():
    cache = TTLCache(ttl=10.0)
    assert cache.get("missing") is None


def test_overwrite_key():
    cache = TTLCache(ttl=10.0)
    cache.set("k", 1)
    cache.set("k", 2)
    assert cache.get("k") == 2


def test_clear():
    cache = TTLCache(ttl=10.0)
    cache.set("a", 1)
    cache.set("b", 2)
    cache.clear()
    assert cache.get("a") is None
    assert cache.get("b") is None


def test_ttl_expiry():
    cache = TTLCache(ttl=0.05)
    cache.set("x", "value")
    time.sleep(0.1)
    assert cache.get("x") is None


def test_ttl_not_expired():
    cache = TTLCache(ttl=5.0)
    cache.set("y", "alive")
    assert cache.get("y") == "alive"


def test_multiple_keys():
    cache = TTLCache(ttl=10.0)
    cache.set("a", 100)
    cache.set("b", 200)
    assert cache.get("a") == 100
    assert cache.get("b") == 200


def test_store_analysis_object():
    from func9.models import Func9State
    cache = TTLCache(ttl=10.0)
    cache.set("state", Func9State.SURGING)
    assert cache.get("state") == Func9State.SURGING
