class BatchDataIterator:
    def __init__(self, data_source, batch_size):
        self.data_source = iter(data_source)  
        self.batch_size = batch_size

    def __iter__(self):
        return self

    def __next__(self):
        batch = []
        try:
            for _ in range(self.batch_size):
                batch.append(next(self.data_source))
        except StopIteration:
            if not batch:  
                raise
        return batch

student_records = [f"Student_{i}" for i in range(1, 21)]  
batch_iterator = BatchDataIterator(student_records, batch_size=5)

for batch in batch_iterator:
    print("Processing batch:", batch)
