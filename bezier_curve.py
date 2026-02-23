import matplotlib.pyplot as plt

def fact(n):
    if n>1:
        return n*fact(n-1)
    else:
        return 1


def nCr(n,r):
    return fact(n)/(fact(r)*fact(n-r))

def BEZ(u,k,n):
    return (u**k)*((1-u)**(n-k))*nCr(n,k)

def beziar_curve(xc,yc):
    n=len(xc)-1

    xcp=[]
    ycp=[]


    u=0
    esp=0.01


    while u < 1.01:
        x, y = 0, 0
        for i in range( n+1 ):
            x += BEZ(u, i, n) * xc[i]
            y += BEZ(u, i, n) * yc[i]
        xcp.append(x)
        ycp.append(y)
        u += esp
        plt.clf()
        plt.plot(xc, yc, label="control graph")
        plt.plot(xcp, ycp, label="bezier curve")
        plt.grid()
        plt.legend()
        plt.pause(0.01)

    plt.show()
        
def main():
    x=[10,30,65,100]
    y=[-10,80,-10,80]

    beziar_curve(x,y)


if __name__=="__main__":
    main()
