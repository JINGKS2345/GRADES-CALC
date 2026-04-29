# PERALTA, PRECIOUS PAULINE M.
# BSIT-2B

print ("\n**************************************************\n")
print("GRADES CALCULATOR") # just a title
print ("\n**************************************************\n")

# using a function to validate the user inputs
def get_grades(label):
   while True: # i used this condition 'cuz it helps the program to repeat until it's given a valid input.
      try:
            grades = float(input(f"Enter {label} grade: ")) # float for decimal inputs
            if 0 <= grades <= 100: # setting an if else condition to make the program runs smoothly.
                return grades #returs valid grade
            else: 
                print ("Invalid input. Please enter a grade between 0 and 100.")
      except ValueError: # used for input that's not a number.
            print ("Invalid input. Please enter a numeric value.") 
      
# input grades
g1 = get_grades("first")
g2 = get_grades("second")        
g3 = get_grades("third")
        
# list
grades = [g1, g2, g3]
 
# tuple
grades_tuple = tuple(grades)

# computes the average of the grades
average = sum(grades) / 3

print ("\n**************************************************\n")

# results
print("Grades:", grades_tuple)
print("Average:", average)

print ("\n**************************************************\n")

# checks if the student passed or failed
if average >= 75 and average: #s etting an if else condition to identify the status of the user's average.
    print ("Congratulations! You passed.\n") #\n to print next line
else:
    print ("Sorry, you failed. Better luck next time.\n")
