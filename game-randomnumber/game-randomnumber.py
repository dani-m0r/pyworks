import random

score = 0
play= "yes"

while play == "yes":

	r=random.randint(0,10)
	print("\nGuess the number: 0 to 10.")

	for i in range(3):
		g=int(input("Choose a number:"))
	
		if g==r:
			print("Victory")
			score += 1
			break
		elif g > r:
			print("Too high")
		else:
			print("Too low")
	
	else:
		print("You lose, the number was:",r)

	print("Score:",score)
	play = input("Play again?: ").lower()
print("Final score:", score)
