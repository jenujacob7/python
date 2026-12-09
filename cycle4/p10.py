def permutation(n,r):
	fn=1
	for i in range(1,n+1):
		fnr=1
		for j in range(1,(n-r)+1):
			fnr*=j
		fn*=i
	print(f'Permuatation:{fn/fnr}')

def combination(n,r):
	fn=1
	for i in range(1,n+1):
		fn*=i
	fr=1
	for i in range(1,r+1):
		fnr=1
		for j in range(1,(n-r)+1):
			fnr*=j
		fr*=i
	d=fr*fnr
	print(f'Combination:{fn/d}')

n=int(input("Total available Objects:"))
r=int(input("Objects taken at a time:"))

permutation(n,r)
combination(n,r)
