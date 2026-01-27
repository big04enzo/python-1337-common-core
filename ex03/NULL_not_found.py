def NULL_not_found(obj) :
	if obj is None:
		print("Nothing: None",type(obj))
	elif type(obj) == float:
		print("Cheese: nan",type(obj))
	elif type(obj) == int:
		print("Zero: 0",type(obj))
	elif type(obj) == str  and obj == "":
		print("Empty: ",type(obj))
	elif type(obj) == bool and obj == False:
		print("Fake: False",type(obj));
	else :
		return 1
	return 0
