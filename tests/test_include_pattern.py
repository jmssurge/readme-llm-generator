import fnmatch

def test_py_pattern():
    assert fnmatch.fnmatch('foo.py', '*.py')
    assert fnmatch.fnmatch('bar/foo.py', '*.py')
    assert fnmatch.fnmatch('baz/qux/foo.py', '*.py')
    assert not fnmatch.fnmatch('foo.pyc', '*.py')
