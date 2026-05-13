#Part 1: For each of the following functions, determine the Big O space complexity and explain your reasoning.

# Function A is O(n) because it creates a new string that is the reverse of the input string, which requires space proportional to the length of the input.
def reverse_string(s):
    return s[::-1]

# Function B is O(n) because it creates a new dictionary to store letter counts, which requires space proportional to the number of unique characters in the input string.
def count_letters(text):
    counts = {}
    for char in text:
        counts[char] = counts.get(char, 0) + 1
    return counts

# Function C is O(n²) because it creates a new list of pairs, which can grow quadratically with the size of the input list.
def matrix_identity(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]

# Function D is O(1) because it only uses a fixed amount of space to store the total, regardless of the size of the input list.
def running_sum(numbers):
    total = 0
    for num in numbers:
        total += num
    print(total)


# Part 2: You have a function that processes a large CSV file (5 million rows). You need to find all duplicate email addresses. Write two approaches: one that loads all emails into a set (fast, more memory), and one that sorts the file and scans for adjacent duplicates (slower, less memory). In a comment above each, note the time and space complexity.
# Approach 1: Load all emails into a set
# Time Complexity: O(n)
# Space Complexity: O(n)
def find_duplicates_set(emails):
    seen = set()
    duplicates = set()
    for email in emails:
        if email in seen:
            duplicates.add(email)
        else:
            seen.add(email)
    return list(duplicates)

# Approach 2: Sort the file and scan for adjacent duplicates
# Time Complexity: O(n log n)
# Space Complexity: O(1) if sorting in-place, otherwise O(n)
def find_duplicates_sort(emails):
    emails.sort()
    duplicates = []
    for i in range(1, len(emails)):
        if emails[i] == emails[i - 1]:
            duplicates.append(emails[i])
    return duplicates

# Which would you choose for a machine with 4GB RAM? Which for a machine with 64GB RAM? Explain your reasoning.
# For a machine with 4GB RAM, I would choose the sorting approach (find_duplicates_sort) because it has a lower space complexity (O(1) if sorting in-place), which is important when memory is limited. The set approach (find_duplicates_set) could potentially use a lot of memory if there are many unique email addresses, which could lead to memory issues on a machine with limited RAM. 
# For a machine with 64GB RAM, I would choose the set approach (find_duplicates_set) because it is faster (O(n) time complexity) and the machine has enough memory to handle the potentially large set of unique email addresses. The sorting approach (find_duplicates_sort) would be slower due to its O(n log n) time complexity, and since memory is not a concern, the faster approach is preferable.