def lcm(a,s,c,m):
    random=[]
    while True:
        random.append(s)
        s=((a*s) + c)%m
        if s == random[0]:
            break
    return random


def main():
    a=13
    s=3
    c=5
    m=64
    random=lcm(a,s,c,m)

    print(random)


if __name__=="__main__":
    main()
