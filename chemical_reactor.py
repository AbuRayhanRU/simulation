import matplotlib.pyplot as plt

def chemical_reactor(A,B,C,k1,k2,end_t,dt):
    time=0

    substance_a=[]
    substance_b=[]
    substance_c=[]
    time_series=[]

    while time<=end_t:
        substance_a.append(A)
        substance_b.append(B)
        substance_c.append(C)
        time_series.append(time)

        k2c=k2*C
        k1ab=k1*A*B

        A+=(k2c-k1ab)*dt
        B+=(k2c-k1ab)*dt
        C+=(2*k1ab-2*k2c)*dt

        time+=dt

        plt.clf()
        plt.plot(time_series,substance_a,label="a")
        plt.plot(time_series,substance_b,label="b")
        plt.plot(time_series,substance_c,label="c")
        plt.xlim(0,end_t)
        plt.legend()
        plt.pause(0.001)
    plt.show()

def main():
    chemical_reactor(100,50,0,0.008,0.002,10,0.1)


if __name__=="__main__":
    main()
