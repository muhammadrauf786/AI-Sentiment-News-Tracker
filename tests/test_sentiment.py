import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from feed_reader import load_cache, save_cache

def test_feed_cache_io(tmp_path):
    processed = {"https://example.com/1", "https://example.com/2"}
    save_cache(tmp_path, processed)
    
    loaded = load_cache(tmp_path)
    assert len(loaded) == 2
    assert "https://example.com/1" in loaded
    assert "https://example.com/2" in loaded
