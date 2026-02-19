if __name__ == '__main__':
    # Initialize an empty list to store student data as nested lists.
    students = []
    
    # Initialize an empty set to store unique scores for efficient finding of the second lowest.
    scores = set()

    # Read the number of students.
    # The `_` is used as a placeholder variable since the loop index is not needed.
    num_students = int(input())
    
    for _ in range(num_students):
        # Read the student's name and score.
        name = input()
        score = float(input())
        
        # Add the student's data (name and score) to the 'students' list.
        students.append([name, score])
        
        # Add the score to the 'scores' set to keep track of unique grades.
        scores.add(score)
    
    # Sort the unique scores to easily find the second lowest.
    # Converting the set to a list allows for indexing.
    sorted_scores = sorted(list(scores))
    
    # The second lowest score is the second element in the sorted list (at index 1).
    second_lowest_score = sorted_scores[1]
    
    # Initialize a list to hold the names of students with the second lowest score.
    second_lowest_students = []
    
    # Iterate through the 'students' list to find names matching the second lowest score.
    for name, score in students:
        if score == second_lowest_score:
            second_lowest_students.append(name)
            
    # Sort the names alphabetically.
    second_lowest_students.sort()
    
    # Print each name on a new line.
    for name in second_lowest_students:
        print(name)
