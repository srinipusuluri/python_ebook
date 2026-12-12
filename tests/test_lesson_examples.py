from lessons import __doc__  # package marker; lesson examples are runnable scripts

def test_repository_has_38_lesson_directories():
    import os
    root = os.path.join(os.path.dirname(__file__), "..", "lessons")
    folders = [x for x in os.listdir(root) if os.path.isdir(os.path.join(root, x))]
    assert len(folders) == 38
