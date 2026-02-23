class Activity:
    def __init__(self,name,d):
        self.name=name
        self.d=d
        self.successor=[]
        self.predecessor=[]
        self.es=self.ef=self.ls=self.lf=self.st=0

def main():
    activity={}
    names=[]
    with open("precedence-relationship.txt","r") as file:
        for line in file:
            data=line.strip().split()
            name=data[0]
            d=int(data[1])

            activity[name]=Activity(name,d)
            names.append(name)
    
            if len(data)>2:
                preds=data[2].split(',')
                activity[name].predecessor=preds

                for p in preds:
                    activity[p].successor.append(name)

    #forward

    for name in names:
        max_f=0
        for p in activity[name].predecessor:
            max_f=max(max_f,activity[p].ef)
        activity[name].es=max_f
        activity[name].ef=max_f+activity[name].d

    #backward

    for name in reversed(names):
        min_f=9**10

        if not activity[name].successor:
            activity[name].lf=activity[name].ef
        else:
            for s in activity[name].successor:
                min_f=min(min_f,activity[s].ls)
            activity[name].lf=min_f
        activity[name].st=activity[name].lf-activity[name].ef
        activity[name].ls=activity[name].lf-activity[name].d

    print ("task-> ES EF LS LF ST")
    ctritical_path=""
    for name in names:
        act=activity[name]
        print(f"{act.name}      ->{act.es:02d} {act.ef:02d} {act.ls:02d} {act.lf:02d} {act.st:02d}")

        if act.st == 0:
            ctritical_path+=name+" -> "
    print(f"critical_path ={ctritical_path}")

if __name__=="__main__":
    main()
    


    



