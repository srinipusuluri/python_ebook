"""Lesson 17: Iterators and Generators."""

def read_large_records(path):
    with open(path, encoding="utf-8") as file:
        for line in file:
            if line.strip():
                yield line.strip()

def chunked(items, size):
    batch = []
    for item in items:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch

for batch in chunked(range(10), 3):
    print(batch)
