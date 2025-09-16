def maxBeer(n):
    bottle=lid=beer=n//2
    
    while bottle>=2 or lid>=4:
        if bottle>=2:
            bottle-=2
            beer+=1
            lid+=1
            bottle+=1
            
        if lid>=4:
            lid-=4
            beer+=1
            bottle+=1
            lid+=1
            
    return beer

if __name__=="__main__":
    n=int(input())
    print(maxBeer(n))

