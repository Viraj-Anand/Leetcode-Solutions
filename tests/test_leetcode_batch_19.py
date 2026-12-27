from helpers import load_solution, build_tree


def _sol(folder, slug):
    return load_solution(f"{folder}/{slug}.py")


def test_word_search_ii():
    s = _sol("212-word-search-ii", "word-search-ii")
    board = [list("oaan"), list("etae"), list("ihkr"), list("iflv")]
    assert sorted(s.findWords(board, ["oath", "pea", "eat", "rain"])) == ["eat", "oath"]
    assert s.findWords([list("ab"), list("cd")], ["abcb"]) == []
    assert s.findWords([list("a")], ["a"]) == ["a"]
    # a cell cannot be reused within a word
    assert s.findWords([list("aa")], ["aaa"]) == []
    # prefix words both found
    assert sorted(s.findWords([list("abc")], ["a", "ab", "abc"])) == ["a", "ab", "abc"]


def test_sum_of_left_leaves():
    s = _sol("404-sum-of-left-leaves", "sum-of-left-leaves")
    assert s.sumOfLeftLeaves(build_tree([3, 9, 20, None, None, 15, 7])) == 24
    assert s.sumOfLeftLeaves(build_tree([1])) == 0
    assert s.sumOfLeftLeaves(build_tree([1, None, 2])) == 0
    assert s.sumOfLeftLeaves(build_tree([1, 2])) == 2
    assert s.sumOfLeftLeaves(None) == 0


def test_queue_reconstruction_by_height():
    s = _sol("406-queue-reconstruction-by-height", "queue-reconstruction-by-height")
    assert s.reconstructQueue([[7, 0], [4, 4], [7, 1], [5, 0], [6, 1], [5, 2]]) == [
        [5, 0], [7, 0], [5, 2], [6, 1], [4, 4], [7, 1]]
    assert s.reconstructQueue([[6, 0], [5, 0], [4, 0], [3, 2], [2, 2], [1, 4]]) == [
        [4, 0], [5, 0], [2, 2], [3, 2], [1, 4], [6, 0]]
    assert s.reconstructQueue([[1, 0]]) == [[1, 0]]


def test_fizz_buzz():
    s = _sol("412-fizz-buzz", "fizz-buzz")
    assert s.fizzBuzz(1) == ["1"]
    assert s.fizzBuzz(3) == ["1", "2", "Fizz"]
    assert s.fizzBuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]
    out = s.fizzBuzz(15)
    assert out[-1] == "FizzBuzz" and out[9] == "Buzz" and out[11] == "Fizz"
    assert len(s.fizzBuzz(10000)) == 10000


def test_two_sum_iv_bst():
    s = _sol("653-two-sum-iv-input-is-a-bst", "two-sum-iv-input-is-a-bst")
    t = build_tree([5, 3, 6, 2, 4, None, 7])
    assert s.findTarget(t, 9) is True
    assert s.findTarget(t, 28) is False
    # same element must not be used twice
    assert s.findTarget(build_tree([1]), 2) is False
    assert s.findTarget(build_tree([2, 1, 3]), 4) is True
    assert s.findTarget(None, 0) is False


def test_all_paths_source_target():
    s = _sol("797-all-paths-from-source-to-target", "all-paths-from-source-to-target")
    assert sorted(s.allPathsSourceTarget([[1, 2], [3], [3], []])) == [[0, 1, 3], [0, 2, 3]]
    got = s.allPathsSourceTarget([[4, 3, 1], [3, 2, 4], [3], [4], []])
    assert sorted(got) == sorted([[0, 4], [0, 3, 4], [0, 1, 3, 4], [0, 1, 2, 3, 4], [0, 1, 4]])
    assert s.allPathsSourceTarget([[1], []]) == [[0, 1]]


def test_stone_game():
    s = _sol("877-stone-game", "stone-game")
    assert s.stoneGame([5, 3, 4, 5]) is True
    assert s.stoneGame([3, 7, 2, 3]) is True
    assert s.stoneGame([1, 2]) is True
    assert s.stoneGame([2, 1]) is True


def test_sort_array_by_parity():
    s = _sol("905-sort-array-by-parity", "sort-array-by-parity")
    for nums in ([3, 1, 2, 4], [0], [1, 3, 5], [2, 4], [1, 2, 3, 4, 5, 6, 0]):
        out = s.sortArrayByParity(list(nums))
        assert sorted(out) == sorted(nums)
        k = sum(1 for x in nums if x % 2 == 0)
        assert all(x % 2 == 0 for x in out[:k]) and all(x % 2 for x in out[k:])
