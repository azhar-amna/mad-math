import random

print ("----------")
print ("--|v|AD---")
print ("--| |ATH--")
print ("----------")

print ("")
print ("WELCOME TO MAD MATH!!!")
print ("")

while True:

	print ("Please Select Mode Of Play")
	print ("1. Play 10 games.")
	print ("2. Play till your fill.")
	mode = input("Enter your choice (1/2): ")

	if mode == "1":
		print ("----------")
		print ("Here are your 10 Games 👇")
		print ("----------")
		score = 0
		operators = ("+","-","*","//")

		for x in range (1,11):
			operator = random.choice(operators)
			number1 = random.randint(1,10)
			number2 = random.randint(1,10)

			question =f"{number1} {operator} {number2}"
			print (f"Question {x}/10: {question}")
			answer = (input("Enter your answer: "))

			correct_ans = eval(question)

			try:
				answer = int(answer)
			except ValueError:
				print ("⚠️ Please enter a number!")
				print ("You lost a point 😢")
				print ("----------")
				continue

			if answer == correct_ans:
				score += 1
				print ("Correct!🎉")
				print ("----------")
			else:
				print ("Incorrect!😿")
				print (f"Correct answer: {correct_ans}")
				print ("----------")


		print (f"Your score: {score}/10")
		break

	elif mode == "2":
		print ("----------")
		print ("Play till you are 😵")
		print ("Press q to quit")
		print ("----------")

		score = 0
		x = 0
		operators = ("+","-","*","//")
		while True:
			x += 1
			operator = random.choice(operators)
			number1 = random.randint(1,10)
			number2 = random.randint(1,10)

			question =f"{number1} {operator} {number2}"
			print (f"Question {x}: {question}")
			answer = (input("Enter your answer: "))

			if answer == "q":
				break
			else:
				try:
					answer = int(answer)
				except ValueError:
					print ("⚠️ Please enter a number!")
					print ("You lost a point 😢")
					print ("----------")
					continue
				correct_ans = eval(question)

				if answer == correct_ans:
					score += 1
					print ("Correct!🎉")
					print ("----------")
				else:
					print ("Incorrect!😿")
					print (f"Correct answer: {correct_ans}")
					print ("----------")

		print ("----------")
		print (f"Your score: {score}/{x-1}")
		print ("----------")
		break
	else:
		print ("----------")
		print ("Invalid Input!")
		print ("----------")
