with open("C:/Users/Lenovo/Desktop/P1616_1.txt",'r') as f:
    lines = f.readlines()
    for line in lines[1:]:
        l1=line.split()
        if (int(l1[0]))<=116:
            print(l1)