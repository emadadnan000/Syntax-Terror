#<---------------------------------------------FILE DESCRIPTION------------------------------------->
#All game content lives here as dictionaries and lists.

#<--dict multiple-choice-questions-->

# options key's value is a list of which each element will be displayed as an option of MCQ.
# answer serves as key holding the value number on which the correct answer lies on options index.
# code key is used for the window code to be displayed in the game. [In loops and nested loops and list]

#<--dict debug-->

# code key is used to display code in the game.
# answers hold the list of one or more than one possibilities of correct answer.

#<--dict interrogation-->

# code holds the list that will be shown in the display window 
# answers hold the answer to that question, the data type is string.
#<-------------------------------------------------------------------------------------------------->


LEVELS = {

    #LEVEL TYPE 1

    "multiple-choice-questions": {
        "title": "Line-Up",
        "topics": {
            "data types": [
                {
                    "question": "Which of these is a string?",
                    "options": [42, 4.2, "'42'", True],
                    "answer": 2,
                    "hint": "Think about how we write dialogues.",
                },
                {
                    "question": "What is the type of 3.14?",
                    "options": ["int", "float", "str", "bool"],
                    "answer": 1,
                    "hint": "What does a seal do on water?",
                },
                {
                    "question": "What is 10/4?",
                    "options": [2, 2.5, 3, 2.0],
                    "answer": 1,
                    "hint": "Two types of divisions.",
                },
                {
                    "question": "What is 7%3?",
                    "options": [2, 1, 0, 3],
                    "answer": 1,
                    "hint": "Something rhyming with Calculus.",
                },
                {
                    "question": "Which line turns the text '9' "
                                "into a number?",
                    "options": ["str('9')", "int('9')", "print('9')",
                                "convert_to_int('9')"],
                    "answer": 1,
                    "hint": "Built-in helpers.",
                },
                {
                    "question": "What does '3' * 3 give?",
                    "options": ["333", "'9'", "An error", 9],
                    "answer": 0,
                    "hint": "String repetition.",
                },
                {
                    "question": "What is int(7.9) + round(2.5)?",
                    "options": [9,10,9.5,True],
                    "answer": 0,
                    "hint": "int gives whole number and round halves to the"
                    "nearest even number.",
                },
                {
                    "question": "Which of these is False?",
                    "options": ['bool("False")', 'bool(" ")', 'bool([0])', 'bool(0.0)'],
                    "answer": 3,
                    "hint": "Non-Empty strings, False in quotations and single spaces are True.",
                },
                {
                    "question": "What does 0.1 + 0.2 == 0.3 gives?",
                    "options": [True, False, "Error", None],
                    "answer": 1,
                    "hint": "Think of comparison operators.",
                },
                {
                    "question": "What does print(type(True+True)) shows?",
                    "options": ["<class 'bool'>", "<class 'int'>", "<class 'str'>", "Error" ],
                    "answer": 1,
                    "hint": "God help those who study hard, and think even harder.",
                }
            ],
            "loops": [
                {
                    "question": "How many times does a loop over range(4)?",
                    "options": [3, 4,5,"Forever"],
                    "answer": 1,
                },
                {
                    "question": "What does range(1,4) produce?",
                    "options": [[1,2,3,4], [0,1,2,3], [1,2,3], [2,3,4]],
                    "answer": 2,
                },
                {
                    "question": "Which keyword leaves a loop immediately?",
                    "options": ["continue", "break", "pass", "skip"],
                    "answer": 1,
                },
                {
                    "question": "What does continue do inside a loop?",
                    "options": ["Ends the loop",
                                "Skips the rest of this round and goes to the next",
                                "Restarts the program",
                                "Nothing"],
                    "answer": 1,
                },
                { 
                    "question": "How many times does print run?",
                    "code": [
                        "x = 5",
                        "while x > 0:",
                        "    print(x)",
                        "    x -= 2",
                    ],
                    "options": [2, 3, 4, 5],
                    "answer": 1,
                },
                {
                    "question": "What does range(10,0,-3) gives?",
                    "options" : [[10,7,4,1],[10,7,4],[9,6,3],[10,7,4,1,-2]],
                    "answer": 0,
                },
                {
                    "question": "What is total at the end?",
                    "code": [
                        "total = 0",
                        "for i in range(1,6):",
                        "    if i % 2 == 0:",
                        "        continue",
                        "    total += i"],
                    "options": [9,15,6,8],
                    "answer": 0,
                },
                {
                    "question": "Which loop never runs?",
                    "options": ["for i in range(0):",
                                "for i in range(1):",
                                "for i in range(-1,0):",
                                "while True:"],
                    "answer": 0,
                },
                {
                    "question": "How many times is 'HI' printed?",
                    "code": ["n=10",
                            "while n>1:",
                            "    n=n//2",
                            "    print('HI')"],
                    "options": [4,5,3,2],
                    "answer": 2,
                },
                {
                    "question": "What is printed?",
                    "code": ["for i in range(3):", 
                            "    i=i+10", 
                            "print(i)"],
                    "options": [2,12,10,3],
                    "answer": 1,
                }

            ],
            "nested loops and lists": [
                {
                    "question": "For name=['Ana', 'Bo', 'Cy'], what is name[1]?",
                    "options": ['Ana', 'Bo', 'IndexError', 'Cy'],
                    "answer": 1,
                },
                {
                    "question": "What is len([1,2,4])?",
                    "options": [3,4,5,1],
                    "answer": 0,
                },
                {
                    "question": "What is len([1])?",
                    "options": [3,4,5,1],
                    "answer": 3,
                },
                {
                    "question": "What is len([1,2,3,4])?",
                    "options": [3,4,5,1],
                    "answer": 1,
                },
                {
                    "question": "Which method adds an item to the end of a list?",
                    "options": ['add()', 'append()', 'insert_end()', 'push()'],
                    "answer": 1,
                },
                {
                    "question": "For nums = [1,2,3], what is nums[-1]?",
                    "options": [1,3,'An error', -1],
                    "answer" : 1,
                },
                {
                    "question": "How many times does print run?",
                    "code": ["for i in range(3):", 
                            "    for j in range(2):", 
                            "        print(i,j)"],
                    "options": [5,6,8,9],
                    "answer": 1,
                },
                {
                    "question": "What is [1,2,3,4,5][1:4]?",
                    "options": [[2,3,4], [1,2,3,4], [1,2,3],[2,4]],
                    "answer": 0,
                },
                {
                    "question": "For grid = [[1,2,3], [4,5,6]], what is len(grid[0]) + len(grid)?",
                    "options": [5,6,3,2],
                    "answer": 0,
                },
                {
                    "question": "What does it print?",
                    "code": ["x=[[0]*2]*2", "x[0][0]=1", "print(x)"],
                    "options": ["[[1, 0], [0, 0]]", "[[1, 1], [1, 1]]", 
                                "[[1, 0], [1, 0]]","An error"],
                    "answer": 2,
                }
            ],
        },
    },

    #LEVEL TYPE 2

    "debug": {
        "title": "Case Files",
        "topics": {
            "data types": [
                {
                    "question": "Should print Age: 15, but it crashes. "
                                "Fix the line.",
                    "code": ['print("Age: " + 15)'],
                    "answers": ['print("Age: " + str(15))',
                                'print("Age:", 15)'],
                },
                {
                    "question": "Should store the text Zara in name, but it crashes.",
                    "code": ["name: zara"],
                    "answers":['name = "Zara"'],
                },
                {
                    "question": "Should print 8, but crashes.",
                    "code": ['print("5" + 3)'],
                    "answers": ["print(5+3)", "print(int('5')+3)"],
                },
                {
                    "question": "Should add 1 to the number user types in, but it fails.",
                    "code": ["total = input('Number:') + 1"],
                    "answers": ["total = int(input('Number:')) + 1"],
                },
                {
                    "question": "Should print 10(rounded), but it prints 9. Fix the second line.",
                    "code": ["price = 9.99", "print(int(price))"],
                    "answers": ["print(round(price))"],
                },
                {
                    "question": "Should print 3, but it prints 3.5.",
                    "code": ["print(7/2)"],
                    "answers": ["print(7//2)"],
                },
                {
                    "question": "Should print 12, but it prints 3333. Fix the last line.",
                    "code": ["a = '3'", "b = '4'", "print(a*b)"],
                    "answers" : ["print(int(a) * int(b))"],
                },
                {
                    "question": "Should print nothing, because is_ready is False, but it prints Go!."
                                "Fix the first line.",
                    "code": ["is_ready = 'False'", 
                            "if is_ready:",
                            "    print('Go!')"],
                    "answers": ["is_ready = False"],
                },
                {
                    "question": "Should print True, but it prints False.",
                    "code": ["print(0.1 + 0.2 == 0.3)"],
                    "answers": ["print(round(0.1 + 0.2, 1) == 0.3)"],
                },
                {
                    "question": "Should print 3, but it crashes.",
                    "code": ["print(int('3.7'))"],
                    "answers": ["print(int(float('3.7')))", "print(int(3.7))"],
                }
            ],
            "loops": [
                {
                    "question": "Should print 1 to 5, but it stops at 4. "
                                "Fix the first line.",
                    "code": ["for i in range(1, 5):", "    print(i)"],
                    "answers": ["for i in range(1, 6):"],
                },
                {
                    "question": "Should print 0,1,2. But it crashes. Fix the first line.",
                    "code": ["for i in range(3)", "    print(i)"],
                    "answers": ["for i in range(3):"],
                },
                {
                    "question": "Should print 0 to 4, but it crashes. Fix the first line.",
                    "code": ["for i in range 5:", "    print(i)"],
                    "answers": ["for i in range(5):"],
                },
                {
                    "question": "Should count down 3,2,1 and stop, but it never ends."
                                "Add a missing line.",
                    "code": ["n=3", "while n>0:","    print(n)"],
                    "answers": ["    n -= 1", "    n=n-1"],
                },
                {
                    "question": "Should print 6, but it prints 3. Fix the line inside the loop.",
                    "code": ["total = 0","for i in range(1,4):","    total=i","print(total)"],
                    "answers": ["    total+=i","    total = total+i"],
                },
                {
                    "question": "Should print only 2,4,6, but it prints 2 to 6. Fix the first line.",
                    "code": ["for i in range(2,7):","    print(i)"],
                    "answers": ["for i in range(2,7,2):"],
                },
                {
                    "question": "Should print 10 down to 1, but it stops at 2. Fix the first line.",
                    "code": ["for i in range(10,1,-1):","    print(i)"],
                    "answers": ["for i in range(10,0,-1):"],
                },
                {
                    "question": "Should print 15, but it prints 10, I wonder why!..",
                    "code": ["total = 0", "for i in range(5):", "    total+=i","print(total)"],
                    "answers": ["for i in range(1,6):"],
                },
                {
                    "question": "Should print only the first multiple of 7 (which is 7) "
                                "and then stop, but it prints all of them. Add the missing line.",
                    "code":["for i in range(1, 51):","    if i % 7 == 0:","    print(i)"],
                    "answers": ["    break"],
                },
                {
                    "question": "Should print 10(sum of the digits of 1234), but the answer is wrong."
                    "Fix the line inside the loop.",
                    "code": ["n = 1234",
                        "total=0", 
                        "while n>0:",
                        "    total+=n%10",
                        "    n=n/10",
                        "print(total)"],
                    "answers": ["    n = n // 10", "    n //= 10"]
                }
            ],
            "nested loops and lists": [
                {
                    "question": "Should print mango, but it crashes.",
                    "code": ["fruits = ['apple', 'mango']", "print(fruits[2])"],
                    "answers": ["print(fruits[1])", "print(fruits[-1])"],
                },
                {
                    "question": "Should add to 4 to the list, but it crashes. Fix the second line.",
                    "code": ["num = [1,2,3]", "num.add(4)"],
                    "answers": ["num.append(4)"],
                },
                {
                    "question": "Should print 3, but it crashes. Fix the second line.",
                    "code": ["num = [1,2,3]", "print(len[num])"],
                    "answers": ["print(len(num))"],
                },
                {
                    "question": "Should print 3 rows of 3 stars, but it prints one long row of 9."
                                "Add the missing line.",
                    "code": ["for i in range(3):",
                            "    for j in range(3):", 
                            "        print('*', end='')"],
                    "answers": ["    print()"],
                },
                {
                    "question": "Should print 3, but it crashes.",
                    "code": ["grid=[[1,2],[3,4]]","print(grid[2][0])"],
                    "answers": ["print(grid[1][0])"],
                },
                {
                    "question": "Should print 4,5,6, but it crashes at the end. Fix the second line.",
                    "code": ["nums=[4,5,6]", "for i in range(len(nums)+1):","    print(nums[i])"],
                    "answers": ["for i in range(len(nums)):"],
                },
                {
                    "question": "Should print a staircase of 1,2 and 3 stars, but the first line is empty."
                                "Fix the print line.",
                    "code": ["for i in range(3):", "    print('*'*i)"],
                    "answers": ["    print('*'*(i+1))"],
                },
                {
                    "question": "Should print 10, but it crashes. Make a fix in line 5 so it adds every number.",
                    "code": ["grid = [[1, 2], [3, 4]", 
                             "total = 0",
                             "for row in grid:",
                             "    for n in row:"
                             "        total = row",
                             "print(total)"],
                    "answers": ["total += n", "total = total + n"],
                },
                {
                    "question": "Should print 1, but it crashes.",
                    "code": ["grid=[[1,2],[3,4]]","print(grid[2][0])"],
                    "answers": ["print(grid[0][0])"],
                },
                {
                    "question": "It should remove all even numbers. Fix the loop line.",
                    "code": ["nums = [2,4,6,7]", 
                            "for n in nums:",
                            "    if n % 2==0:",
                            "        nums.remove(n):",
                            "print(nums)"],
                    "answers": ["for n in nums[:]:"],
                },
            ],
        },
    },

    #LEVEL TYPE 3

    "output": {
        "title": "Interrogation",
        "topics": {
            "data types": [
                {
                    "question": "What does this code print?",
                    "code": ['print("5" + "3")'],
                    "answers": "53",
                },
                {
                    "question": "What does this code prints?",
                    "code": ["print(7//2)"],
                    "answers": "3",
                },
                {
                    "question": "What does this code print?",
                    "code": ["print(len('python'))"],
                    "answers": "6",
                },
                {
                    "question": "What does this code print?",
                    "code": ["x=10","y=3","print(x%y)"],
                    "answers": "1",
                },
                {
                    "question": "What does this code print?",
                    "code": ["print(int('4') + int('6'))"],
                    "answers": "10",
                },
                {
                    "question": "What does this code output?",
                    "code": ["print('ab'*3)"],
                    "answers": "ababab",
                },
                {
                    "question": "What does this code output?",
                    "code": ["print(10/5)"],
                    "answers": "2.0",
                },
                {
                    "question": "What does this code outputs?",
                    "code": ["print(round(2.5), round(3.5))"],
                    "answers": '2 4',
                },
                {
                    "question": "What does this code prints?",
                    "code": ["a='7'", "b=int(a)+1", "print(a+str(b))"],
                    "answers": "78",
                },
                {
                    "question": "What does this code output?",
                    "code": ["print(bool(''), bool(' '), bool(0), bool('0'))"],
                    "answers": "False True False True",
                },
            ],
            "loops": [
                {
                    "question": "What does this code prints?",
                    "code": ["for i in range(3):","    print(i)"],
                    "answers": "0 1 2",
                },
                {
                    "question": "What does this code print?",
                    "code": ["for i in range(1,4):", "    print(i*2)"],
                    "answers": "2 4 6",
                },
                {
                    "question": "What does this code prints?",
                    "code": ["n=3","while n>0:","    n-=1","print(n)"],
                    "answers": "0",
                },
                {
                    "question": "What does this code print?",
                    "code": [
                        "total = 0",
                        "for i in range(1, 5):",
                        "    total += i",
                        "print(total)",
                    ],
                    "answers": "10",
                },
                {
                    "question": "What does this code print?",
                    "code": ["for i in range(10,0,-3):","    print(i)"],
                    "answers": "10 7 4 1",
                },
                {
                    "question": "What does this code output?",
                    "code": ["for i in range(5):", 
                            "    if i == 3:",
                            "        break",
                            "    print(i)"],
                    "answers": "0 1 2",
                },
                {
                    "question": "What does this code output?",
                    "code": ["for i in range(5):", 
                            "    if i % 2 == 0:",
                            "        continue",
                            "    print(i)"],
                    "answers": "1 3",
                },
                {
                    "question": "What does this code prints?",
                    "code": ["x = 1",
                             "while x < 50:",
                             "    x *=3",
                             "print(x)"],
                    "answers": "81",
                },
                {
                    "question": "What does this code print?",
                    "code": ["count =0",
                             "for i in range(1,21):",
                             "    if i%3 == 0 and i%5 != 0:",
                             "        count += 1",
                             "print(count)"],
                    "answers": "5",
                },
                {
                    "question": "What does this prints?",
                    "code": ["n = 6",
                            "steps = 0",
                            "while n != 1:",
                            "    if n % 2 == 0:"
                            "        n = n // 2",
                            "    else:",
                            "        n = 3 * n + 1",
                            "    steps += 1",
                            "print(steps)"],
                    "answers": "8",
                },
            ],
            "nested loops and lists": [
                {
                    "question": "What does this code prints?",
                    "code": ["nums = [4,5,6]", "print(nums[0])"],
                    "answers": "4",
                },
                {
                    "question": "What does this output?",
                    "code": ["nums = [1,2]", "nums.append(3)","print(len(nums))"],
                    "answers": "3",
                },
                {
                    "question": "What does this code output?",
                    "code": ["print([1,2,3][-1])"],
                    "answers": "3",
                },
                {
                    "question": "What does this code print?",
                    "code": [
                        "for i in range(2):",
                        "    for j in range(2):",
                        "        print(i, j)",
                    ],
                    "answers": "0 0 0 1 1 0 1 1",
                },
                {
                    "question": "What does this code output?",
                    "code": ["grid[[1,2],[3,4]]", "print(grid[1][0])"],
                    "answers": "3",
                },
                {
                    "question": "What does this code output?",
                    "code": ["nums = [10,20,30,40]", "print(nums[1:3])"],
                    "answers": "[20,30]",
                },
                {
                    "question": "What does this code output?",
                    "code": ["for i in range(3)","    print('*'*(i+1))"],
                    "answers": "* ** ***",
                },
                {
                    "question": "What does this code prints?",
                    "code": ["count =0",
                             "for i in range(1,4):",
                             "    for j in range(i,4):",
                             "        count+=1",
                             "print(count)"],
                    "answers": "6",
                },
                {
                    "question": "What does this code output?",
                    "code": ["a=[1,2]",
                             "b = a",
                             "b.append(3)",
                             "print(a, len(b))"],
                    "answers": "[1,2,3] 3",
                },
                {
                    "question": "What does this print?",
                    "code": ["nums = [2,4,6,7]",
                             "for n in nums:",
                             "    if n % 2 == 0:",
                             "        nums.remove(n)",
                             "print(nums)"],
                    "answers": "[4,7]"
                },
            ],
        },
    },
}

# One dictionary for all memes (used by title: Case Files only).
MEMES = {
    "meme1": {"image": "meme1.jpg"},
    "meme2": {"image": "meme2.jpg"},
    "meme3": {"image": "meme3.jpg"},
    "meme4": {"image": "meme4.jpg"},
    "meme5": {"image": "meme5.jpg"},
}





# CODE BELOW IS OUR TESTER FOR PROJECT AND SHOULD NOT BE GRADED. 
# AS THIS WAS DONE TO DEMONSTRATE OUR CODE IS WORKING RIGHT.
# -----------------------------------------#
# TESTING OUR CODE                         #
# -----------------------------------------#
# The code below runs only when this file is executed directly.
if __name__ == "__main__":
    # ----------------------------------------------#
    # TESTING YOUR CODE ON VISIBLE TEST CASES       #
    # Run this file and manually check whether      #
    # your function produces the expected output.   #
    # ----------------------------------------------#
    print("Levels:", list(LEVELS.keys()))
    # Should print:
    # Levels: ['multiple-choice-questions', 'debug', 'output']

    for lvl, info in LEVELS.items():
        # Count how many questions are inside all the topics for this level
        total_q = 0
        for topic_questions in info["topics"].values():
            total_q += len(topic_questions)

        topic_count = len(info["topics"])
        print("Level:", lvl, "| Game name:", info["title"])
        print("  Has", topic_count, "topics and", total_q, "questions in total.")

    print("Memes:", list(MEMES.keys()))
    # Should print:
    # Memes: ['meme1', 'meme2', 'meme3', 'meme4', 'meme5']

    #Preview one sample question from each level to see how data is accessed
    print("\n--- Sample check (making sure I can read questions and answers) ---")

    sample_mcq = LEVELS["multiple-choice-questions"]["topics"]["data types"][0]
    print("  Sample MCQ:", sample_mcq["question"])
    print("  Sample MCQ right answer:", sample_mcq["options"][sample_mcq["answer"]])
    print(sample_mcq)
    print(sample_mcq["hint"])

    sample_debug = LEVELS["debug"]["topics"]["data types"][0]
    print("  \nSample Debug:", sample_debug["question"])
    print("  \nSample Debug accepted answers:", sample_debug["answers"])

    sample_output = LEVELS["output"]["topics"]["data types"][0]
    print("  \nSample Output:", sample_output["question"], "| Code:", sample_output["code"])
    print("  \nSample Output answer:", sample_output["answers"])


    mcq_question = LEVELS["multiple-choice-questions"]["topics"]["data types"][0]
    debug_question = LEVELS["debug"]["topics"]["data types"][8]
    interrogation_question = LEVELS["output"]["topics"]["nested loops and lists"][9]
    print(mcq_question)
    print()
    print(debug_question)
    print()
    print(interrogation_question)
    print()
    print(MEMES["meme3"])