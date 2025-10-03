def agregateScores(scores):
    aggregate={}

    for entry in scores:
        name=entry['name']
        if name not in aggregate:
            aggregate[name]={'Total':0}
        for sub,score in entry.items():
            if sub!='name':
                aggregate[name][sub]=score
                aggregate[name]["Total"]+=score
    return aggregate


n=int(input("Enter number of score entries:  "))
scores=[]

for i in range(n):
    name=input("Enter name: ")
    subject=input("Enter subject:")
    score=int(input("Enter score: "))

    scores.append({'name':name,'subject':subject,'score':score})

aggregate=agregateScores(scores)
print(aggregate)
