import random
import time
import numpy as np


class Student: #create a class to work with for the evaluation in practice

    def __init__(self, id, year, gpa):
        self.id = id
        self.year = year
        self.gpa = gpa



def makestud(n):

    randomnum = random.seed(42)
    
    students = []
    for i in range(n):
        year = random.randint(1, 4)

        gpa = round(random.uniform(2.0, 4.0), 2)
        students.append(Student(i, year, gpa))

    
    return students

    
def makearr(studs):

    year_list = []

    gpa_list = []

    for i in studs:

        year_list.append(i.year)

        gpa_list.append(i.gpa)

    return np.array(year_list), np.array(gpa_list)



            #testing 1

def test_sgpa_slower(students): #test slower version of the implementation

    total = 0
    count = 0

    for s in students: #simple loops

        if s.year == 4:

            total = total + s.gpa
            count = count + 1

    return total / count


def test_sgpa_faster(years, gpas): #test faster version made with numpy

    seniors = years == 4      #compare and return true if the student is senior

    return np.mean(gpas[seniors]) #only count avg gpa for seniors

#testing 2

def sum_cols(table):

    total = 0
    size = len(table)

    for col in range(size):

        total = total + np.sum(table[:, col])

    return total


def sum_rows(table):

    total = 0
    size = len(table)

    for row in range(size):

        total = total + np.sum(table[row, :])

    return total



     

def measure(func, *args):

    best = 999999

    for i in range(5): #measure the  run 5 times to get the best time

        start = time.perf_counter()
        func(*args)
        end = time.perf_counter()

        ms = (end - start) * 1000

        if ms < best:
            best = ms

    return best



            #tests

def demo1_test():               #compare lists with numpy  arrays

    print("Demo 1: average GPA of seniors")

    studs = makestud(10000)
    years, gpas = makearr(studs)
    print("slow answer:", round(test_sgpa_slower(studs), 4))
    print("fast answer:", round(test_sgpa_faster(years, gpas), 4))

    for n in [10000, 100000, 1000000]:      #loop to test 3 different numbers of students

        studs = makestud(n)
        years, gpas = makearr(studs)

        slow = measure(test_sgpa_slower, studs)
        fast = measure(test_sgpa_faster, years, gpas)

        print()
        print("students:", n)
        print("slow time:", round(slow, 2), "ms")
        print("fast time:", round(fast, 2), "ms")
        print("speedup:", round(slow / fast, 1))


def demo2_test():       # compares reading a table by columns and by rows

    print()
    print("Demo 2: sum of a square table")


    for size in [1000, 2000, 4000]:     #loop to test 3 different table sizes



        table = np.random.rand(size, size)      #table filled with random numbers

        slow = measure(sum_cols, table)
        fast = measure(sum_rows, table)

        print()
        print("table size:", size)
        print("slow time:", round(slow, 2), "ms")
        print("fast time:", round(fast, 2), "ms")
        print("speedup:", round(slow / fast, 1))



demo1_test()
demo2_test()



