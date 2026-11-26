"""Find shared word chunks and calculate document similarity."""


def make_chunks(words, chunk_size):
    """Make every group of chunk_size consecutive words."""
    chunks = []

    for index in range(len(words) - chunk_size + 1):
        chunk_words = words[index:index + chunk_size]
        chunk = " ".join(chunk_words)
        chunks.append(chunk)

    return chunks


def count_shared_chunks(words_a, words_b, chunk_size):
    """Count chunks from the first file that also appear in the second."""
    chunks_a = make_chunks(words_a, chunk_size)
    chunks_b = set(make_chunks(words_b, chunk_size))
    shared_count = 0

    # Count each matching chunk from file A once.
    checked_chunks = set()
    for chunk in chunks_a:
        if chunk in chunks_b and chunk not in checked_chunks:
            shared_count = shared_count + 1
            checked_chunks.add(chunk)

    return shared_count


def calculate_similarity(words_a, words_b):
    """Return the overlap percentage and supporting chunk counts.

    Check both 3-word and 5-word chunks. The larger chunk count helps when
    short insertions break exact 3-word matches. The score uses the shorter
    document as the denominator so added text does not hide copied content.
    """
    shared_3_word = count_shared_chunks(words_a, words_b, 3)
    shared_5_word = count_shared_chunks(words_a, words_b, 5)

    # Use the higher overlap count to tolerate a few inserted words.
    if shared_5_word > shared_3_word:
        shared_count = shared_5_word
        chunk_size = 5
    else:
        shared_count = shared_3_word
        chunk_size = 3

    shorter_word_count = min(len(words_a), len(words_b))
    if shorter_word_count == 0:
        return 0, shared_count, chunk_size

    # Each shared chunk represents chunk_size words from the shorter file.
    matched_words = shared_count * chunk_size
    if matched_words > shorter_word_count:
        matched_words = shorter_word_count

    percentage = matched_words / shorter_word_count * 100
    return percentage, shared_count, chunk_size
