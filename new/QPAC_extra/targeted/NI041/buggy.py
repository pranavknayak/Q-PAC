import statistics
batches = tuple([18/128, 18/128, 23/128, 23/128])
estimate = statistics.mean(batches)
