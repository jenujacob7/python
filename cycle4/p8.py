def compare(a,b,n):
	if (a[:n]==b[:n]): return True
	else: return False

a=input("Enter first string:")
b=input("Enter second string:")
n=int(input("Enter the limit:"))

if compare(a,b,n): print(f'the first {n} characters of {a} and {b} are the same')
else: print(f'the first {n} characters of {a} and {b} are not same')
