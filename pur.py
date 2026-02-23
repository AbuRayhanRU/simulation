import matplotlib.pyplot as plt

def pure_pursuit(xb,yb,xf,yf,s):
    x_fighter=[]
    y_fighter=[]

    t=0
    escape_d,caught_d=900,10


    while True:
        if t >= len(xb):
            print("escape")
            break

        x_fighter.append(xf)
        y_fighter.append(yf)
        d=(((xf-xb[t])**2)+((xf-xb[t])**2))**0.5
        print(f"Time: {t} | Distance: {d:.2f} | Fighter Pos: ({xf:.1f}, {yf:.1f})")

        plt.clf()
        plt.title("simulation of pur_pursuit")
        plt.plot(x_fighter,y_fighter,label="figher",marker="o")
        plt.plot(xb[0:t+1],yb[0:t+1],label="bomber",marker="o")
        plt.xlim(-100,300)
        plt.ylim(-100,200)
        plt.legend()
        plt.grid()
        plt.pause(1)
        if d<=caught_d:
            print(f"caught{t}")
            break
        if d>escape_d or t>=len(xb):
            print(f"escape{t}")
            break
        sin=(yb[t]-yf)/d
        cos=(xb[t]-xf)/d

        xf+=cos*s
        yf+=sin*s
        t+=1

    plt.show()
    plt.close()

def main():
    xb = [80, 90, 99, 108, 116, 125, 133, 141, 151, 160, 169, 179, 180,187,196,204,212]
    yb = [0, -2, -5, -9, -15, -18, -23, -29, -28, -25, -21, -20, -17,-15,-17,-19,-20]
    xf, yf = 0, 50
    s = 20

    pure_pursuit(xb,yb,xf,yf,s)

if __name__=="__main__":
    main()

