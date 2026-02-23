class Activity:
    def __init__(self, name, duration):
        self.name = name 
        self.duration = duration 
        self.predecessors = [] 
        self.successors = [] 
        self.es = self.ef = self.ls = self.lf = self.st = 0 

def main():
    activities = {}
    names = []

    # 1. Read the text file and build the dependencies
    with open("precedence-relationship.txt", "r") as file:
        for line in file:
            data = line.strip().split()
            name = data[0]
            duration = int(data[1])
            
            activities[name] = Activity(name, duration)
            names.append(name)
            
            # If the task has predecessors, link them
            if len(data) > 2:
                preds = data[2].split(",")
                activities[name].predecessors = preds
                for p in preds:
                    activities[p].successors.append(name)

    # 2. FORWARD PASS (Finds Earliest Start & Finish)
    for name in names:
        max_early_finish = 0
        for predecessor in activities[name].predecessors:
            max_early_finish = max(max_early_finish, activities[predecessor].ef)
        
        activities[name].es = max_early_finish
        activities[name].ef = max_early_finish + activities[name].duration

    # 3. BACKWARD PASS (Finds Latest Start & Finish)
    for name in reversed(names):
        if not activities[name].successors:
            activities[name].lf = activities[name].ef
        else:
            min_latest_start = 10 ** 9
            for successor in activities[name].successors:
                min_latest_start = min(min_latest_start, activities[successor].ls)
            activities[name].lf = min_latest_start
            
        activities[name].ls = activities[name].lf - activities[name].duration
        activities[name].st = activities[name].ls - activities[name].es

    # 4. Print Results & Critical Path
    critical_path = ""
    print("Task -> ES EF LS LF ST")
    for name in names:
        act = activities[name]
        print(f"{name}    -> {act.es:02d} {act.ef:02d} {act.ls:02d} {act.lf:02d} {act.st:02d}")
        if act.st == 0:
            critical_path += name + " -> "
            
    print(f"\nCritical Path: {critical_path[:-4]}")

if __name__ == "__main__":
    main()