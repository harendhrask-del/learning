number1 = input("write a number: ")
try:
	convertnumber1 = int(number1)
	isnumber = True
except ValueError:
	isnumber = False
if isnumber == True:
	#start if number true block
	number2 = input("write another number: ")
	try:
		convertnumber2 = int(number2)
		isnumber = True
	except ValueError:
		isnumber = False
	if isnumber == True:
		Answer = convertnumber1+convertnumber2
		print ("The sum of",convertnumber1,"and",convertnumber2,"is",Answer)
	else:
		print ("Error:give valid number")
else:
	#put else block
	print ("Error: give valid number")
