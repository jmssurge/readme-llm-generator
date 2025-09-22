import fnmatch


def matches_include(pattern, path):
    # Use fnmatch.fnmatch to check if the given pattern matches the path
    return fnmatch.fnmatch(path, pattern)


def test_include_pattern():
    pattern = '*.py'
    # Test cases that should match
    assert matches_include(pattern, 'foo.py'), 'Direct file should match'
    assert matches_include(pattern, 'dir/foo.py'), 'Nested file should match'
    assert matches_include(pattern, 'dir/subdir/foo.py'), 'Deeply nested file should match'
    # Test cases that should not match
    assert not matches_include(pattern, 'foo.txt'), 'Non-py file should not match'
    assert not matches_include(pattern, 'dir/foo.txt'), 'Nested non-py file should not match'
    # Additional test: mixed slashes
    assert matches_include(pattern, 'dir\\foo.py'), 'Backslashes case should match on Windows style path'


if __name__ == '__main__':
    test_include_pattern()
    print("All tests passed.")
