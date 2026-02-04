"""
CS3C, Assignment #3, Timing Matrix Multiplication
Stephanie Wang

This program implements the function mulmat which is a matrix multiply function that
can multiply rectangular matrices, and raises a ValueError when numbers are not equal.
It also includes the SparseMatrixMul class, which has a subclass of SparseMatrix from assignment02.
This class multiplies two sparse matrices by looping only through the non-default values in the first matrix
and matching with the corresponding values in the second matrix.
"""


from sparse_matrix import SparseMatrix


def mulmat(a, b):
    """
    Multiply two matrices stores as lists of lists.
    :param a: the first matrix
    :param b: the second matrix
    :return: the matrix output of a x b as a list of lists
    """


    if not isinstance(a, list) or len(a) == 0:
        raise ValueError("matrix a cannot be an empty list")
    if not isinstance(a[0], list) or len(a[0]) == 0:
        raise ValueError("matrix a needs to have at least one row and one column")

    if not isinstance(b, list) or len(b) == 0:
        raise ValueError("matrix b cannot be an empty list")
    if not isinstance(b[0], list) or len(b[0]) == 0:
        raise ValueError("matrix b needs to have at least one row and one column")

    a_row = len(a)    # outer length
    a_col = len(a[0]) # length of first row
    b_row = len(b)
    b_col = len(b[0])

    for row_list in a:
        if len(row_list) != a_col:
            raise ValueError("matrix a is not the same as number of columns")

    for row_list in b:
        if len(row_list) != b_col:
            raise ValueError("matrix b is not the same as number of columns")

    # compatible for multiplication
    if a_col != b_row:
        raise ValueError("not compatible for multiplication")

    # result
    matrix_output = []
    for i in range(a_row):
        row = []
        for j in range(b_col):
            row.append(0)
        matrix_output.append(row)

    for i in range(a_row):  # row a
        for j in range(b_col):  # colums b
            total_sum = 0
            for t in range(a_col):  # inner
                total_sum += a[i][t] * b[t][j]
            matrix_output[i][j] = total_sum

    return matrix_output


class SparseMatrixMul(SparseMatrix):
    """
    This class shows that uses 0 as the default value. This class multiplies two sparse matrices
    by passing through the non-zero entries in each row of the first matrix and pairing them with
    the matching column values from the second matrix. The result only stores non-zero products.
    """


    def __init__(self, nrows, ncols):
        # Not allowing default_value to be specified, because the only one that works is 0.
        super().__init__(nrows, ncols, 0)

    def __matmul__(self, other):
        if not isinstance(other, SparseMatrixMul):
            raise TypeError("not SparseMatrix")
        if self._ncols != other._nrows: # the num of self-columns should match with the num of other-rows
            raise ValueError("not compatible for multiplication")

        product =  SparseMatrix(self._nrows, other._ncols, 0)   # default value is 0

        for i in range(self._nrows):
            for j in range(other._ncols):
                total = 0
                for non_zero in self._get_row_list(i):
                    col_num = non_zero.col
                    value_self = non_zero.value
                    value_other = other.get(col_num, j) # retrieve values in other matrix
                    if value_other != 0:
                        total += value_self * value_other   # keeps adding up
                if total != 0:
                    product.set(i, j, total)

        return product





"""
- What are your expected big O of mulmat() and SparseMatrixMul.__matmul__(), and why?

For mulmat(), since it has three nested loops, so it is expected to show as n x n x n = n³.
For SparseMatrixMul.__matmul__(), it is also expected to show n x n x n = n³, but since it skips zeros and only loops through non-zero entries, 
it is faster then the time it takes to run mulmat().

- What are the actual growth rates as a function of n of mulmat(), numpy, SparseMatrixMul.__matmul__() based on the observed/measured timings, 
and how you derive them? Are they what you expected? 
Please include all your measurement numbers in tabular format in your analysis. 
If you know how to do it, graphing them (e.g. using Google Sheets) will really help with this; if you do this, please include a link to it.

Everytime the size was increased doubling, for example 100 to 200 or 300 to 600, the running time went up approximately about 8 times. 
This matches with the idea of n x n x n = n³. 
The result matched with my expectations, since all three function grew at a rate close to n³, the only I did not except is for
the SparseMatrixMul.__matmul__(), the 300 -> 600 is around 10 instead of 8. 

Function	                Size Range	Time    	Time    	Ratio	Growth
mulmat()	                100 → 200	0.04866275	0.37602108	7.73	 n³
	                        300 → 600	1.34584796	11.75097299	8.73	 n³
numpy.matmul()	            100 → 200	0.00039746	0.00323008	8.13	 n³
	                        300 → 600	0.00983838	0.08216400	8.35	 n³
SparseMatrixMul.matmul()    100 → 200	0.01071812	0.08979787	8.38	 n³
	                        300 → 600	0.33619829	3.37179629	10.03	 n³
Overall, the measured growth rates matched the expected n³.

- Comparison of the performance of the different implementations.  Which one is the fastest?  Slowest?  What's your best guess as to why?

numpy is the fastest, followed by SparseMatrixMul.__matmul__(), and the slowest is mulmat().
Because NumPy keeps all the data in the same type and layout, it can access and use memory much faster then regular Python lists. 
The SparseMatrixMul.__matmul__() method skips over the zero values and only multiplies the non-zero entries, which saves time.
The mulmat() function is the slowest because it uses simple Python loops.
"""









