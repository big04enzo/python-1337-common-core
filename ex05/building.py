import sys


if len(sys.argv ) != 2:
	print("AssertionError: more than one argument is provided")
	a = 0
	b= 0
	d = 0
	k = 0
	for c in sys.argv[1]:
	 try:
        num = int(sys.argv[1])
        a +=1
	except ValueError:
        char = str(sys.argv[1])
		b +=1

	print(a)
	print(b)
		
	