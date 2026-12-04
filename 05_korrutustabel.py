for suurus in (6, 10):
    print(f"Korrutustabel {suurus} x {suurus}")
    for i in range(1, suurus + 1):
        for j in range(1, suurus + 1):
            print("{:>3}".format(j * i), end=" ")
        print()
    print()
