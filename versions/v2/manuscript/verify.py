"""Exact coefficient checks for the labelled toroidal Potts transfers."""

from collections import defaultdict
from itertools import permutations


def set_mark(state, site, mark):
    return state[:site] + (mark,) + state[site + 1:]


def join(state, first, second):
    left, right = state[first], state[second]
    if left == right:
        return state
    if left == 0:
        return set_mark(state, first, right)
    if right == 0:
        return set_mark(state, second, left)
    return None


def detach(state, site):
    mark = state[site]
    if mark == 0:
        return state, 1
    if state.count(mark) == 2:
        return set_mark(state, site, 0), 0
    return None, 0


def factor(vector, site, width, horizontal):
    output = defaultdict(int)
    for (state, q_power, v_power), coefficient in vector.items():
        if horizontal:
            output[state, q_power, v_power] += coefficient
            joined = join(state, site, (site + 1) % width)
            if joined is not None:
                output[joined, q_power, v_power + 1] += coefficient
        else:
            output[state, q_power, v_power + 1] += coefficient
            detached, closes = detach(state, site)
            if detached is not None:
                output[detached, q_power + closes, v_power] += coefficient
    return {key: value for key, value in output.items() if value}


def transfer(vector, width):
    return row(vector, width, range(width))


def row(vector, width, bonds):
    for site in reversed(bonds):
        vector = factor(vector, site, width, True)
    for site in reversed(range(width)):
        vector = factor(vector, site, width, False)
    return vector


def sign(state):
    inversions = sum(left > right for index, left in enumerate(state) for right in state[index + 1:])
    return (-1) ** inversions


def width_two():
    basis = ((0, 1), (1, 0), (1, 1))
    diagonal = {(1, 1): 1, (0, 2): 3, (0, 3): 1}
    opposite = {(0, 2): 2, (0, 3): 1}
    from_pair = {(0, 1): 1, (0, 2): 2, (0, 3): 1}
    to_pair = {(0, 3): 2, (0, 4): 1}
    pair_diag = {(0, 2): 1, (0, 3): 2, (0, 4): 1}
    columns = ((diagonal, opposite, to_pair), (opposite, diagonal, to_pair),
               (from_pair, from_pair, pair_diag))
    for state, column in zip(basis, columns):
        expected = {(target, *powers): coef for target, poly in zip(basis, column)
                    for powers, coef in poly.items()}
        if transfer({(state, 0, 0): 1}, 2) != expected:
            raise ValueError("Width 2: coefficient mismatch with Chang and Shrock (6.2)")
    print("Width 2: all 9 matrix entries agree with Chang and Shrock (6.2).")
    numeric_diagonal = [sum(coef * 2**q_power for (q_power, _), coef in poly.items())
                        for poly in (diagonal, opposite, from_pair, to_pair, pair_diag)]
    same, other, incoming, outgoing, pair = numeric_diagonal
    determinant = (same - other - 2) * ((same + other - 2) * (pair - 2) - 2 * incoming * outgoing)
    if determinant != -10:
        raise ValueError("Width 2: determinant mismatch at (q,v)=(2,1)")
    print(f"Width 2: det(T - 2I) = {determinant} at (q,v) = (2,1).")


def check(label, width, states, output, multiplier):
    expected = {(state, q_power, v_power): coef * factor_coef
                for state, coef in states.items()
                for q_power, v_power, factor_coef in multiplier}
    if output != expected:
        raise ValueError(f"{label}, width {width}: coefficient mismatch")
    print(f"{label}, width {width}: {len(states)} signed states; {len(expected)} nonzero coefficients agree.")


def main():
    width_two()
    for width in range(2, 7):
        states = {state: sign(state) for state in permutations(range(width))}
        vector = {(state, 0, 0): coef for state, coef in states.items()}
        check("Square singleton vector", width, states, transfer(vector, width),
              ((0, width, 1), (1, width - 1, 1)))
        if width % 2 == 0:
            honeycomb = row(row(vector, width, range(0, width, 2)), width, range(1, width, 2))
            check("Honeycomb singleton vector", width, states, honeycomb,
                  ((0, 2 * width, 1), (1, 2 * width - 1, 2), (2, 2 * width - 2, 1)))
        if width >= 3:
            pairs = {join(state, state.index(0), (state.index(0) + 1) % width): coef
                     for state, coef in states.items()}
            if len(pairs) != len(states):
                raise ValueError(f"Width {width}: pair state collision")
            pair_vector = {(state, 0, 0): coef for state, coef in pairs.items()}
            check("Square pair vector", width, pairs, transfer(pair_vector, width),
                  ((0, width, 1), (0, width + 1, 1)))


if __name__ == "__main__":
    main()
