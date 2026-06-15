def countdown(n):
    if n > 0:
        print(n)
        countdown(n-1)
countdown(100)
#prime numbers
prime={
    n for n in range(100,1,-1)
    if all (n%d !=0 for d in range (2, int(n**0.5)+1))
}
print( *prime , sep="\n")
