num=int(input("guess a number between 1 and 50"))
secret=27
if num >= 30:
    print ("you are cold!! only 4 tries left!")
elif num <= 20:
  print ("you are cold try again only 2 chances left! hint the number is bigger than 20!! ")
elif num >= 25:
   print ("you are super duper close you are very hot!! 1 chance left!!!")
if num==27:
   print (" you are as hot as the sun!! you are correct you win!!")
else:
   print ("im sorry you lost!!")