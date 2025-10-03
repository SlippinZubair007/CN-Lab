def sort(d):
    keys=list(d.keys())
    n=len(keys)

    for i in range(n-1):
        for j in range(0,n-i-1):
            if keys[j]<keys[j+1]:
                swap=keys[j]
                keys[j]=keys[j+1]
                keys[j+1]=swap
    sd={}

    for k in keys:
        sd[k]=d[k]

    return sd

n=int(input("Enter number of score entries:  "))
scores={}

for i in range(n):
    subject=input("Enter subject:")
    score=int(input("Enter score: "))
    scores[subject]=score

aggregate=sort(scores)
print(aggregate)