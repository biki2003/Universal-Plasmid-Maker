def find_ori_gc_skew(sequence, window_size=500):
    """
    Finds origin of replication using GC skew method.
    Returns candidate ORI sequence and its central position.
    """

    skew = 0
    skew_list = [0]

    for base in sequence:
        if base == 'G':
            skew += 1
        elif base == 'C':
            skew -= 1

        skew_list.append(skew)

    min_index = skew_list.index(min(skew_list))

    start = max(0, min_index - window_size // 2)
    end = min(len(sequence), min_index + window_size // 2)

    ori_sequence = sequence[start:end]

    return ori_sequence, min_index
