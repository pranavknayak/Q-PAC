import statistics
batches = tuple([96/128, 93/128, 97/128, 95/128, 99/128, 100/128, 94/128, 98/128, 97/128])
estimate = statistics.mean(batches)
