def even_odd(array):
	count_even=0
	count_odd=0
	for i in array:
		if i%2==0:
			count_even=count_even+1
		else:
			count_odd=count_odd+1
	print("The Count of Even numbers are== ",count_even)
	print('The Count of Odd numbers are==',count_odd)
	return array
	
array=[]
n=int(input("Enter the size of the Array in the range 1 to 100="))
for i in range(n):
	item=int(input("Enter the numbers from -10⁵ to 10⁵=="))
	array.append(item)

result=even_odd(array)
print(result)