# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 04: Lists & Tuples (Session 04)
# ============================================================
#
#  Name            : Urooba Fatima
#  GitHub username :
#  Date            :
#
#  ⚠ BEFORE YOU START
#  Practise the Session 04 examples and the Week 2 Reference
#  Guide first. Try every question yourself before asking for
#  help. Errors are part of learning!
#
#  HOW TO SUBMIT
#  1. Write your code under each question in this file.
#  2. Run the file in VS Code and make sure it works.
#  3. Rename it to:  yourname_task_04.py   (no spaces)
#                    e.g. ali_raza_task_04.py
#  4. Upload it to your GitHub repository.
#  5. Submit your GitHub link as instructed by the team.
#
#  DEADLINE: Friday, 27 November 2026, 9:00 PM (PKT)
#
#  TIP: Code shown inside comments (lines starting with #) does
#  not run. To test it, copy it below and remove the #.
# ============================================================


# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------
# Write your prediction for each snippet. Then copy the code
# below, run it, and check.
#
# 1)  nums = [3, 1, 2]
#     nums.append(5)
#     print(nums)
#     My prediction: [3, 1, 2, 5]
#
# 2)  print([10, 20, 30, 40][1:3])
#     My prediction: [20, 30]
#
# 3)  a = [1, 2]
#     b = a
#     b.append(3)
#     print(a)
#     My prediction: [1, 2, 3]
#
# 4)  x = [5, 2, 8]
#     print(x.sort())
#     My prediction: none
#
# 5)  t = (5,)
#     print(type(t))
#     My prediction: tuple
#
# 6)  print(len([[1, 2], [3, 4]]))
#     My prediction:  2


# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------
# This program should add 88 and 50 to the list, print the
# last mark, print the sorted list, and then try to change a
# point. It has 4 bugs.
#
#     marks = [72, 95, 64]
#     marks.append(88, 50)
#     print("Last:", marks[5])
#
#     best = marks.sort()
#     print("Sorted:", best)
#
#     point = (3, 4)
#     point[0] = 5
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.

# marks = [72, 95, 64]
# marks.extend([88, 50])   ####  append can add only one number
# print("Last:", marks[4])  #### indexing error
# best = sorted(marks)     ####. sort give none
# print("Sorted:", best)


# point = [3, 4]
# point[0] = 5 # tuple can not mutate so change it to list
# print(point)




# ------------------------------------------------------------
# Exercise 3: To-do list manager
# ------------------------------------------------------------
# Write a program with a menu that repeats (while True):
#   1. Add a task      -> ask for a task and append it
#   2. Remove a task   -> ask for a task and remove it
#                         (print a message if it isn't there)
#   3. Show tasks      -> print each task with its number
#   4. Quit            -> break
#
# Example:
#   1) Add  2) Remove  3) Show  4) Quit
#   Choose: 1
#   Task: Practise loops
#   Choose: 3
#   1. Practise loops
#
# Write your code below:

# task = ["add", "remove", "show", "quit"]
# for i in range(len(task)):           
#     print(i + 1, task[i], end= " ")
# print()

# t= input("enter a task: ")
# if t not in task:
#     task.append(t)
# print(task)
# for i in range(len(task)):           
#     print(i +1, task[i], end= " ")
# print()
# r = input("enter a task to remove: ")
# if r  in task:
#     task.remove(r)
#     print(task)
# else:
#     print("task not fornd")

# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: List explorer
# ------------------------------------------------------------
# Ask the user to type 5 numbers on ONE line, separated by
# spaces. Turn them into a list of integers, then print:
#   - the sorted list
#   - the sum, the average, the largest and the smallest
#
# Example:
#   Enter 5 numbers: 12 5 30 8 20
#   Sorted : [5, 8, 12, 20, 30]
#   Sum    : 75
#   Average: 15.0
#   Largest: 30
#   Smallest: 5
#
# Hint: input().split() gives a list of strings. Use a loop
# with int() and append() to build a list of numbers.
#
# Write your code below:
# numbers= []
# for b in range(5):
#     numbers.append(int(input("Enter a number: ")))
# num = sorted(numbers)
# print("Sorted: ", num)
# print("Sum :", sum(numbers))
# average = sum(numbers) / len(numbers)
# print("Average: ", average)
# print("Highest: ", max(numbers))
# print("Smallest: ", min(numbers))



# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------
# Write your prediction first, then run the code to check.
# If your prediction was wrong, write one line explaining why.
#
# 1)  print([1, 2, 3] * 2)
#     My prediction: [1, 2, 3, 1, 2, 3]
#
# 2)  x = [4, 7, 1]
#     x.insert(1, 9)
#     print(x)
#     My prediction: [4, 9, 7, 1]
#
# 3)  y = [1, 2, 2, 3]
#     y.remove(2)
#     print(y)
#     My prediction: [1, 2, 3]
#
# 4)  print(sorted([3, 1, 2], reverse=True))
#     My prediction: [3, 2, 1]
#
# 5)  a, b, c = (1, 2, 3)
#     print(b)
#     My prediction: 2
#
# 6)  print(" ".join(["Code", "Start"]))
#     My prediction: Code Start



# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------
# This program should add "zara" to the list, print every
# name in title case, remove "sara", and print the total.
# It has 4 bugs.
#
#     names = ["ali", "sara", "omar"]
#     names.add("zara")
#
#     for i in range(len(names) + 1):
#         print(names[i].title())
#
#     names.remove("Sara")
#     print("Total:", len(names)
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.

# names = ["ali", "sara", "omar"]
# names.insert(3,"zara")  #### insert not add and position to add

# for i in range(len(names) + 0): 
#     print(names[i].title()) #### index error

# names.remove("sara")  ### value error
# print("Total:", len(names)) # syntax error  bracket not closed


# ------------------------------------------------------------
# Task 4: Remove duplicates (without sets)
# ------------------------------------------------------------
# Start with this list:
#     numbers = [3, 7, 3, 9, 7, 1, 3]
# Build a NEW list that keeps only the first copy of each
# number, in the original order. Use a loop and "not in".
#
# Expected output:
#   [3, 7, 9, 1]
#
# (In Session 05 you'll learn sets, which make this easier.)
#
# Write your code below:

# number = [3, 7, 3, 9, 7, 1, 3]
# new= [3, 7, 9, 1]
# for n in number:
#     if n not in new:
#         new.append(n)


# print(new)

# ------------------------------------------------------------
# Task 5: Your field
# ------------------------------------------------------------
# Solve a small problem from YOUR field using lists or tuples.
# Choose ONE option (or create your own):
#
#   Option A: Codons
#     Ask for a DNA sequence (e.g. ATGGCCTAA). Split it into a
#     list of 3-letter codons using slicing in a loop, then
#     print the list and the number of codons.
#     Example: ['ATG', 'GCC', 'TAA'] -> 3 codons
#
#   Option B: Readings above a threshold
#     Store at least 6 lab readings in a list. Ask for a
#     threshold value and print a new list of the readings
#     above it, plus how many there are.
#
#   Option C: Your own idea
#     Any problem from your subject that uses a list or tuple.
#     Describe it in a comment first.
#
# Write your code below:
# sequence = input("Enter DNA Sequence: ").strip().upper()
# for i in range (0, len(sequence), 3):
#     codon = sequence[i : i + 3]

#     print(codon, end= ",")