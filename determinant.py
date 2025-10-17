# Determinant Finder (3x3 Matrix)
while True:
    iner = input("in you in = y or out = o: ").lower()

    if (iner == 'y'):
        A11 = int(input("Enter number row-1, column-1 A11: "))
        A12 = int(input("Enter number row-1, column-2 A12: "))
        A13 = int(input("Enter number row-1, column-3 A13: "))

        B21 = int(input("Enter number row-2, column-1 B21: "))
        B22 = int(input("Enter number row-2, column-2 B22: "))
        B23 = int(input("Enter number row-2, column-3 B23: "))

        C31 = int(input("Enter number row-3, column-1 B31: "))
        C32 = int(input("Enter number row-3, column-2 B32: "))
        C33 = int(input("Enter number row-3, column-3 B33: "))

        print("<< What determinant you need >>")
        gate_valu = int(input("(row-1 = 1) or (clumn-1 = 0): "))

        if (gate_valu == 1):

            print("row-1 = (a11, a12, a13)")
            determinant = ((A11*((B22*C33)-(B23*C32))) - (A12*((B21*C33)-(B23*C31))) + (A13*((B21*C32)-(B22*C31))))

        elif (gate_valu == 0):
            print("row-1 = (a11, b21, c31)")
            determinant = ((A11*((B22*C33)-(B23*C32))) - (B21*((A12*C33)-(A13*C32))) + (C31*((A12*B23)-(A13*B22))))

        print("\n3x3 Matrix:")
        print(f"{A11}  {A12}  {A13}")
        print(f"{B21}  {B22}  {B23}")
        print(f"{C31}  {C32}  {C33}\n")

        print(f"Determinant Ans: {determinant}")

    elif (iner == 'o'):
        break


