from math import sqrt, floor

# High school mathematics to the rescue!

# Find the index from where the current index originates from
def get_previous_index(index: int, seed_length: int) -> int:
    """
    Aritmethic sum formula can be used for solving how many operations has been 
    done before reaching current index

    S_N = N * ( (1 + N) / 2 ) = (N^2 + N)/2 => 0.5*N^2 + 0.5*N - S_N = 0
    -> We can solve N using the quadratic equation solution formula
    """

    extra_body_len = index - seed_length
    N = floor(-0.5 + sqrt(0.25 + (2 * extra_body_len))) + 1

    # Next we need to find the relative location to the "section" start index
    section_start_index = round(N * ((1 + N) / 2)) + seed_length - (N - 1)
    diff = index - section_start_index

    # This logic I found by just calculating values with example data, seemed to work generally
    section_start_previous = 2 * (N - 1) - 1

    index_previous = section_start_previous - diff
    return index_previous


def get_password(seed, start, length):
    password = ""
    seed_length = len(seed)

    for i in range(start, start + length):
        index = i
        while True:
            if index > seed_length - 1:
                index = get_previous_index(index, seed_length)
            else:
                password += seed[index]
                break

    return password


if __name__ == "__main__":

    with open("input.txt", "r") as file:
        data = file.read().splitlines()

    seed = data[0].split()[1]
    start = int(data[1].split()[2])-1
    length = int(data[2].split()[2])

    silver = get_password(seed, start, length)
    print("Silver:", silver)

    GOLD_OFFSET = 100000000000000
    gold = get_password(seed, start + GOLD_OFFSET, length)
    print("Gold:", gold)