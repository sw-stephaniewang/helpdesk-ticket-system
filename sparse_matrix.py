"""
CS3C, Assignment #2, Sparse Matrices
Stephanie Wang

This program implements a sparse matrix that stores only non-default values
using ordered linked lists for each row. Each row has MatrixEntry objects
sorted by column index for updates. Cell that is not stored represents as
the default value. The class provides methods to set elements,
generate rows or columns as iterators, and print the matrix.
The file demonstrates creating and modifying the matrix,
checking stored and default values, and printing the results,
while the included unit test file verifies all core methods, exception handling,
and generator output.
"""


from linkedlist import OrderedLinkedList


class MatrixEntry:
    """
    This class shows non-default cell in a sparse matrix.
    Each entry stores a column index and the matching value.
    Entries are compared and sorted by column index to set each row
    list ordered for checking and updating.
    """


    def __init__(self, col, value):
        self.col = col
        self.value = value

    def __eq__(self, other):
        if not isinstance(other, MatrixEntry):
            return NotImplemented
        return self.col == other.col

    def __lt__(self, other):
        if not isinstance(other, MatrixEntry):
            return NotImplemented
        return self.col < other.col


class SparseMatrix:
    """
    This class shows a sparse matrix that stores only non-default values.
    Each row is an ordered linked list that holds MatrixEntry objects.
    The matrix sets and gets objects, generating rows or columns as iterators,
    printing all values as the result.
    """


    def __init__(self, nrows, ncols, default_value):
        if nrows <= 0:
            raise ValueError("nrows should be > 0")
        if ncols <= 0:
            raise ValueError("ncols should be > 0")

        self._nrows = nrows
        self._ncols = ncols
        self._default = default_value
        self.clear()    # row starts empty

    def clear(self):
        self._rows = [] # non-default cell
        for i in range(self._nrows):
            self._rows.append(OrderedLinkedList())  # add to empty list per row

    def get(self, row, col):
        if not isinstance(row, int) or not isinstance(col, int):    # check if row or col are integer
            raise IndexError("row and col can not be negative integer")
        if row < 0 or row >= self._nrows or col < 0 or col >= self._ncols:  # check the range
            raise IndexError("row or col out of bounds")

        try:
            return self._rows[row].find(MatrixEntry(col, self._default)).value
        except KeyError:
            return self._default    # cell has not been set

    def set(self, row, col, new_value):
        if not isinstance(row, int) or not isinstance(col, int):
            raise IndexError("row and col can not be negative integer")
        if row < 0 or row >= self._nrows or col < 0 or col >= self._ncols:
            raise IndexError("row or col out of bounds")

        row_list = self._rows[row]

        if new_value == self._default:
            try:
                row_list.remove(MatrixEntry(col, self._default))    # remove from the row if its set before
            except KeyError:
                pass    # do nothing
            return

        try:
            row_list.remove(row_list.find(MatrixEntry(col, self._default))) # prevent duplicates
        except KeyError:
            pass
        row_list.add(MatrixEntry(col, new_value))

    def get_row(self, row):
        if not isinstance(row, int) or not (0 <= row < self._nrows):    # row invalid
            raise IndexError("row invalid or out of bounds")

        row_list = self._rows[row]

        def get_row_gen():
            iterate = iter(row_list)
            entry = next(iterate, None)
            for col in range(self._ncols):
                if entry is not None and entry.col == col:
                    yield entry.value
                    entry = next(iterate, None) # move to the next entry
                else:
                    yield self._default

        return get_row_gen()

    def get_col(self, col):
        if not isinstance(col, int) or not (0 <= col < self._ncols):
            raise IndexError("col invalid or out of bounds")

        def get_col_gen():
            for row in range(self._nrows):
                yield self.get(row, col)    # only go through row value

        return get_col_gen()

    def _get_row_list(self, row):
        return self._rows[row]

    def __str__(self):
        return "\n".join(" ".join(str(value) for value in self.get_row(row))    # in
                         for row in range(self._nrows)) # out


if __name__ == '__main__':
    sm = SparseMatrix(2, 3, -1)            # Allocate a 2x3 sparse matrix with default value -1
    print(f"original sm:\n{sm}")           # Print the whole matrix
    print(f"{len(sm._get_row_list(0))=}")  # Row 0's linked list should have nothing
    sm.set(0, 1, 100)                      # Set row 0 column 1 to 100
    print(f"sm:\n{sm}")                    # Print the whole matrix
    print(f"{len(sm._get_row_list(0))=}")  # Row 0's linked list should have 1 entry
    try:
        sm.get_row(10)                     # This should immediately raise IndexError
        print("get_row() incorrectly did not raise IndexError")
    except IndexError:
        print("get_row() correctly and immediately raises IndexError")
    print("row 0: ", list(sm.get_row(0)))  # Print list of values in row 0
    print("col 1: ", list(sm.get_col(1)))  # Print list of values in column 1



