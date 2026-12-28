import pytest
from razminka.wordcount import chastota


@pytest.fixture
def text_file(tmp_path):
    path = tmp_path / "text.txt"
    path.write_text("Мама мыла раму. Рама, мама, рама!",
                    encoding="utf-8")
    return path


def test_counts(text_file):
    words = chastota(text_file)
    assert words["мама"] == words["рама"] == 2


def test_no_marks(text_file):
    words = chastota(text_file)
    assert "рама," not in words
    assert "раму." not in words


def test_size(text_file):
    assert len(chastota(text_file)) == 4
