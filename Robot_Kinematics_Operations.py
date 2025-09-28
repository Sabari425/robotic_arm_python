import tabulate as t, math as m, numpy as np, sympy as sp
from math import radians, atan2, degrees

from fontTools.misc.cython import returns
from sympy import Matrix


def line(upper_space = 2, no_of_stars = 40, lower_space = 2):
    for i in range(upper_space): print()
    print("*"*no_of_stars)
    for i in range(lower_space): print()
    return

def table(data, headers):
    front, back = "\033[1m", "\033[0m"
    for i in range(len(headers)): d = headers[i]; headers[i] = front + d + back             # for making the header names as bold
    print("\n\n"); print(t.tabulate(data, headers = headers, tablefmt = "fancy_grid", floatfmt=".4f", colalign=("center",)*len(data[0]))); print("\n\n")
    return

def matrix_creation(m=4, n=4):
    # m = int(input("Enter the No. of Rows of 1st Matrix : "))
    # n = int(input("Enter the No. of Columns of 1st Matrix : "))
    # p = int(input("Enter the No. of Rows of 2nd Matrix : "))
    # q = int(input("Enter the No. of Columns of 2nd Matrix : "))

    matrix = [[0.0 for j in range(n)] for i in range(m)]

    print(f"\nEnter the Elements of the {m} x {n} Matrix : ")
    for i in range(m):
        for j in range(n):
            matrix[i][j] = float(input(f"\tEnter the integer in the Position  \'\033[1ma{i + 1}{j + 1}\033[0m\' : "))

    # matrix1 = [[0.0 for j in range(4)] for i in range(4)]
    # matrix2 = [[0.0 for j in range(4)] for i in range(4)]
    #
    # print("\nEnter the Elements of the First Matrix : \n")
    # for i in range(m):
    #     for j in range(n):
    #         matrix1[i][j] = float(input(f"Enter the integer in the Position  \'a{i+1}{j+1}\' : "))
    #
    # print("\nEnter the Elements of the Second Matrix : \n")
    # for i in range(p):
    #     for j in range(q):
    #         matrix2[i][j] = float(input(f"Enter the integer in the Position  \'b{i+1}{j+1}\' : "))

    return matrix

def identity_matrix(n = 4):
    id_matrix = [[0.0 for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j:
                id_matrix[i][j] = 1
    return id_matrix

def matrix_multiplication(matrix1, matrix2):
    if len(matrix1[0]) != len(matrix2):
        print("\nThe Matrix Multiplication is not possible, since the Number of Columns of First Matrix is not equal to the Number of Row of the Second Matrix")
    Result = [[0.0 for j in range(len(matrix2[0]))] for i in range(len(matrix1))]
    for i in range(len(matrix1)):
        for j in range(len(matrix2[0])):
            for k in range(len(matrix1[0])):
                Result[i][j] += matrix1[i][k] * matrix2[k][j]
    return Result

# def display_matrix(matrix):
#     print()
#     for i in range(len(matrix)):
#         for j in range(len(matrix[0])):
#             print(round(matrix[i][j], 4), end='   ')
#         print("\n")
#     return

def display_matrix(matrix):
    print()
    for i in range(len(matrix)):
        for j in range(len(matrix[0])): matrix[i][j] = round(matrix[i][j], 4)

    m = sp.Matrix(matrix)
    sp.pprint(m, use_unicode=True)
    print("\n")
    return

def trans(x = 5.0, y = 5.0, z = 5.0):
    Trans = [[0.0 for j in range(4)] for i in range(4)]
    for i in range(4):
        for j in range(4):
            if i == j: Trans[i][j] = 1
    Trans[0][3], Trans[1][3], Trans[2][3] = x, y, z
    return Trans

def rot_x(x_alpha = 90.0):
    Rot_x = [[0.0 for j in range(4)] for i in range(4)]
    Rot_x[0][0] = Rot_x[3][3] = 1
    Rot_x[1][1] = Rot_x[2][2] = m.cos(radians(x_alpha))
    Rot_x[1][2] = -m.sin(radians(x_alpha))
    Rot_x[2][1] = m.sin(radians(x_alpha))
    return Rot_x

def rot_y(y_beta = 90.0):
    Rot_y = [[0.0 for j in range(4)] for i in range(4)]
    Rot_y[1][1] = Rot_y[3][3] = 1
    Rot_y[0][0] = Rot_y[2][2] = m.cos(radians(y_beta))
    Rot_y[2][0] = -m.sin(radians(y_beta))
    Rot_y[0][2] = m.sin(radians(y_beta))
    return Rot_y

def rot_z(z_gamma = 90.0):
    Rot_z = [[0.0 for j in range(4)] for i in range(4)]
    Rot_z[2][2] = Rot_z[3][3] = 1
    Rot_z[0][0] = Rot_z[1][1] = m.cos(radians(z_gamma))
    Rot_z[0][1] = -m.sin(radians(z_gamma))
    Rot_z[1][0] = m.sin(radians(z_gamma))
    return Rot_z

def rot_n(n_alpha = 90.0):
    Rot_n = [[0.0 for j in range(4)] for i in range(4)]
    Rot_n[0][0] = Rot_n[3][3] = 1.0
    Rot_n[1][1] = Rot_n[2][2] = m.cos(radians(n_alpha))
    Rot_n[1][2] = -m.sin(radians(n_alpha))
    Rot_n[2][1] = m.sin(radians(n_alpha))
    return Rot_n

def rot_o(o_beta = 90.0):
    Rot_o = [[0.0 for j in range(4)] for i in range(4)]
    Rot_o[1][1] = Rot_o[3][3] = 1
    Rot_o[0][0] = Rot_o[2][2] = m.cos(radians(o_beta))
    Rot_o[2][0] = -m.sin(radians(o_beta))
    Rot_o[0][2] = m.sin(radians(o_beta))
    return Rot_o

def rot_a(a_gamma = 90.0):
    Rot_a = [[0.0 for j in range(4)] for i in range(4)]
    Rot_a[2][2] = Rot_a[3][3] = 1
    Rot_a[0][0] = Rot_a[1][1] = m.cos(radians(a_gamma))
    Rot_a[0][1] = -m.sin(radians(a_gamma))
    Rot_a[1][0] = m.sin(radians(a_gamma))
    return Rot_a


def transpose_matrix(matrix):
    transpose = [[0.0 for j in range(len(matrix))] for i in range(len(matrix[0]))]
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            transpose[j][i] = matrix[i][j]
    return transpose

def ordered_matrix_multiplication(t_list):
    # result = [[0.0 for j in range(4)] for i in range(4)]
    if len(t_list) == 1:
        return t_list[0]
    result = matrix_multiplication(t_list[0], t_list[1])
    for i in range(2, len(t_list)):
        result = matrix_multiplication(result, t_list[i])
    return result

def inverse_htm_matrix(matrix):
    inverse = transpose_matrix(matrix)
    rm, p = [[0.0 for j in range(len(matrix[0])-1)] for i in range(len(matrix) - 1)], [[0.0 for j in range(1)] for i in range(len(matrix) - 1)]
    for i in range(len(matrix) - 1):
        for j in range(len(matrix[0]) - 1): rm[i][j] = -inverse[i][j]
    for i in range(len(matrix) - 1): p[i][0] = matrix[i][3]
    p_i = matrix_multiplication(rm, p)

    for i in range(len(matrix) - 1):
        for i in range(len(matrix) - 1): inverse[i][3] = p_i[i][0]
    inverse[3] = [0.0, 0.0, 0.0, 1.0]

    return inverse


def t_cartesian_matrix_creation(x = 5.0, y = 5.0, z = 5.0):
    t_cart = [[0.0 for j in range(4)] for i in range(4)]
    t_cart[0][0] = t_cart[1][1] = t_cart[2][2] = t_cart[3][3] = 1
    t_cart[0][3], t_cart[1][3], t_cart[2][3] = x, y, z
    return t_cart

def t_cylindrical_matrix_creation(r = 5.0, alpha = 45.0, l = 5.0):
    t_cyl = [[0.0 for j in range(4)] for i in range(4)]
    t_cyl[0][0] = m.cos(radians(alpha))
    t_cyl[0][1] = -m.sin(radians(alpha))
    t_cyl[0][2] = r * m.cos(radians(alpha))
    t_cyl[1][0] = m.sin(radians(alpha))
    t_cyl[1][1] = -m.cos(radians(alpha))
    t_cyl[1][2] = r * m.sin(radians(alpha))
    t_cyl[2][3] = l; t_cyl[2][2] = t_cyl[3][3] = 1
    t_cyl[0][1] = t_cyl[1][2] = t_cyl[2][0] = t_cyl[2][1] = t_cyl[3][0] = t_cyl[3][1] = t_cyl[3][2] = 0
    return t_cyl

def t_spherical_matrix_creation(r = 5.0, beta = 45.0, gamma = 45.0):
    t_sphr = [[0.0 for j in range(4)] for i in range(4)]
    t_sphr[0][0] = m.cos(radians(beta)) * m.cos(radians(gamma))
    t_sphr[0][1] = -m.sin(radians(gamma))
    t_sphr[0][2] = m.sin(radians(beta)) * m.cos(radians(gamma))
    t_sphr[0][3] = r * m.sin(radians(beta)) * m.cos(radians(gamma))
    t_sphr[1][0] = m.cos(radians(beta)) * m.sin(radians(gamma))
    t_sphr[1][1] = m.cos(radians(gamma))
    t_sphr[1][2] = m.sin(radians(beta)) * m.sin(radians(gamma))
    t_sphr[1][3] = r * m.sin(radians(beta)) * m.sin(radians(gamma))
    t_sphr[2][0] = -m.sin(radians(beta))
    t_sphr[2][2] = m.cos(radians(beta))
    t_sphr[2][3] = r * m.cos(radians(beta))
    t_sphr[3][3] = 1
    t_sphr[2][1] = t_sphr[3][0] = t_sphr[3][1] = t_sphr[3][2] = 0

    return t_sphr


def parameters_from_t_cartesian(T_cart):
    print("\n\033[1mThe Joint Parameters : \033[0m")
    print("\tp× = ", T_cart[0][3], ", pʏ = ", T_cart[1][3], ", pž = ", T_cart[2][3], "\t\t - ( Position components )")
    print("\n\n")
    return

def parameters_from_t_cylindrical(T_cyl):
    alpha = m.atan(T_cyl[1][3]/T_cyl[0][3])
    r, l= T_cyl[0][3]/m.cos(alpha), T_cyl[2][3]
    print("\nThe Length and Joint Parameters : ")
    print("\tr = ", round(r, 4), ", ɑ = ", round(degrees(alpha), 2), ", l = ", round(l, 4))
    print("\n\n")
    return

def parameters_from_t_spherical(T_sphr):
    print("\nThe Length and Joint Parameters : ")
    gamma = m.atan(T_sphr[1][0]/T_sphr[0][0])
    beta = m.acos(T_sphr[0][0]/m.cos(gamma))
    r = T_sphr[2][3]/m.cos(beta)
    print("\tr = ", round(r, 4), ", ß = ", round(degrees((beta)), 2), ", γ = ", round(degrees((gamma)), 2))
    print("\n\n")
    return


def rpy_matrix_creation(phi_a = 90.0, phi_o = 90.0, phi_n = 90.0):
    rpy_matrix = [[0.0 for j in range(4)] for i in range(4)]
    rpy_matrix[0][0] = m.cos(radians(phi_a)) * m.cos(radians(phi_o))
    rpy_matrix[0][1] = m.cos(radians(phi_a)) * m.sin(radians(phi_o)) * m.sin(radians(phi_n)) - m.sin(radians(phi_a)) * m.cos(radians(phi_n))
    rpy_matrix[0][2] = m.cos(radians(phi_a)) * m.sin(radians(phi_a)) * m.cos(radians(phi_n)) + m.sin(radians(phi_a)) * m.sin(radians(phi_n))
    rpy_matrix[1][0] = m.sin(radians(phi_a) * m.cos(phi_o))
    rpy_matrix[1][1] = m.sin(radians(phi_a)) * m.sin(radians(phi_o)) * m.sin(radians(phi_n)) + m.cos(radians(phi_a)) * m.cos(radians(phi_n))
    rpy_matrix[1][2] = m.sin(radians(phi_a)) * m.sin(radians(phi_o)) * m.cos(radians(phi_n)) - m.cos(radians(phi_a)) * m.sin(radians(phi_n))
    rpy_matrix[2][0] = -m.sin(radians(phi_o))
    rpy_matrix[2][1] = m.cos(radians(phi_o)) * m.sin(radians(phi_n))
    rpy_matrix[2][2] = m.cos(radians(phi_o)) * m.cos(radians(phi_n))
    rpy_matrix[0][3] = rpy_matrix[1][3] = rpy_matrix[2][3] = rpy_matrix[3][0] = rpy_matrix[3][1] = rpy_matrix[3][2] = 0
    rpy_matrix[3][3] = 1

    return rpy_matrix

def euler_matrix_creation(phi = 90.0, theta = 90.0, shai = 90.0):
    euler_matrix = [[0.0 for j in range(4)] for i in range(4)]
    euler_matrix[0][0] = m.cos(radians(phi)) * m.cos(radians(theta)) * m.cos(radians(shai)) - m.sin(radians(phi)) * m.sin(radians(shai))
    euler_matrix[0][1] = -m.cos(radians(phi)) * m.cos(radians(theta)) * m.sin(radians(shai)) - m.sin(radians(phi)) * m.cos(radians(shai))
    euler_matrix[0][2] = m.cos(radians(phi)) * m.sin(radians(theta))
    euler_matrix[1][0] = m.sin(radians(phi)) * m.cos(radians(theta)) * m.cos(radians(shai)) + m.cos(radians(phi)) * m.sin(radians(shai))
    euler_matrix[1][1] = -m.sin(radians(phi)) * m.cos(radians(theta)) * m.sin(radians(shai)) + m.cos(radians(phi)) * m.cos(radians(shai))
    euler_matrix[1][2] = m.sin(radians(phi)) * m.sin(radians(theta))
    euler_matrix[2][0] = -m.sin(radians(theta)) * m.cos(radians(shai))
    euler_matrix[2][1] = m.sin(radians(theta)) * m.sin(radians(shai))
    euler_matrix[2][2] = m.cos(radians(theta))
    euler_matrix[0][3] = euler_matrix[1][3] = euler_matrix[2][3] = euler_matrix[3][0] = euler_matrix[3][1] = euler_matrix[3][2] = 0
    euler_matrix[3][3] = 1

    return euler_matrix



# symbols :  ∲ ∅ ² ₂ Ø ə ɑ ɐ ɒ áॗ ¹ ₁ ∁ ⁿ ò ॰ n ɴ ɳ ṅ ň ó õ ō ⨚ ।

def parameters_from_rpy_method(T_rpy):
    n_x, n_y, n_z, o_x, o_y, a_x, a_y = T_rpy[0][0], T_rpy[1][0], T_rpy[2][0], T_rpy[0][1], T_rpy[1][1], T_rpy[0][2], T_rpy[1][2]
    phi_a_1 = atan2(n_y, n_x)   # answer will come in radians
    phi_o_1 = atan2(-n_z, ((n_x * m.cos(phi_a_1)) + (n_y * m.sin(phi_a_1))))
    phi_n_1 = atan2(((-a_y * m.cos(phi_a_1)) + (a_x * m.sin(phi_a_1))), ((o_y * m.cos(phi_a_1)) - (o_x * m.sin(phi_a_1))))

    print("\n\n\033[1mThe Joint Parameters : \033[0m")
    print("\t∅ɑ₁ : ", round(degrees(phi_a_1), 2), ",\t∅ɑ₂ : ", round(degrees(phi_a_1), 2) + 180, " \t\t\t - ( phi_a )")
    print("\t∅ó₁ : ", round(degrees(phi_o_1), 2), ",\t∅ó₂ : ", round(degrees(phi_o_1), 2) + 180, " \t\t\t - ( phi_o )")
    print("\t∅ɳ₁ : ", round(degrees(phi_n_1), 2), ",\t∅ɳ₂ : ", round(degrees(phi_n_1), 2) + 180, " \t\t\t - ( phi_n )")
    print("\n\033[1mThe Position Parameters : \033[0m")   # × ʏ ý Ý z ž
    print("\tp× = ", T_rpy[0][3], ", pʏ = ", T_rpy[1][3], ", pž = ", T_rpy[2][3], "\t\t - ( Position components )")
    print("\n\n")

def parameters_from_euler_method(T_euler):
    n_x, n_y, o_x, o_y, a_x, a_y, a_z = T_euler[0][0], T_euler[1][0], T_euler[0][1], T_euler[1][1], T_euler[0][2], T_euler[1][2], T_euler[2][2]

    phi = atan2(a_y, a_x)
    if phi < 0: phi = radians(degrees(phi) + 180)
    shai = atan2((-n_x * m.sin(phi) + n_y * m.cos(phi)), (-o_x * m.sin(phi) + o_y * m.cos(phi)))
    theta = atan2((a_x * m.cos(phi) + a_y * m.sin(phi)), a_z)

    print("\n\n\033[1mThe Joint Parameters : \033[0m")
    print("\t∅₁ : ", round(degrees(phi), 2), ",\t∅₂ : ", round(degrees(phi), 2) + 180, " \t\t\t - ( phi )")
    print("\t⨚₁ : ", round(degrees(shai), 2), ",\t⨚₂ : ", round(degrees(shai), 2) + 180, " \t\t\t - ( shai )")
    print("\t⊖₁ : ", round(degrees(theta), 2), ",\t⊖₂ : ", -round(degrees(theta), 2), " \t\t\t - ( theta )")
    print("\n\033[1mThe Position Parameters : \033[0m")  # × ʏ ý Ý z ž
    print("\tp× = ", T_euler[0][3], ",   pʏ = ", T_euler[1][3], ",   pž = ", T_euler[2][3], "\t\t - ( Position components )")
    print("\n\n")


def cart_rpy_matrix_creation(phi_a = 90.0, phi_o = 90.0, phi_n = 90.0, x = 0.0, y = 0.0, z = 0.0):          # 1. Cartesian - RPY
    rpy_matrix = [[0.0 for j in range(4)] for i in range(4)]
    rpy_matrix[0][0] = m.cos(radians(phi_o)) * m.cos(radians(phi_n))
    rpy_matrix[0][1] = -m.cos(radians(phi_a)) * m.sin(radians(phi_n)) + m.sin(radians(phi_a)) * m.sin(radians(phi_o)) * m.cos(radians(phi_n))
    rpy_matrix[0][2] = m.sin(radians(phi_a)) * m.sin(radians(phi_n)) + m.cos(radians(phi_a)) * m.sin(radians(phi_o)) * m.cos(radians(phi_n))
    rpy_matrix[1][0] = m.cos(radians(phi_o)) * m.sin(radians(phi_n))
    rpy_matrix[1][1] = m.cos(radians(phi_a)) * m.cos(radians(phi_n)) + m.sin(radians(phi_a)) * m.sin(radians(phi_o)) * m.sin(radians(phi_n))
    rpy_matrix[1][2] = -m.sin(radians(phi_a)) * m.cos(radians(phi_n)) + m.cos(radians(phi_a)) * m.sin(radians(phi_o)) * m.sin(radians(phi_n))
    rpy_matrix[2][0] = -m.sin(radians(phi_o))
    rpy_matrix[2][1] = m.sin(radians(phi_a)) * m.cos(radians(phi_o))
    rpy_matrix[2][2] = m.cos(radians(phi_a)) * m.cos(radians(phi_o))
    rpy_matrix[0][3], rpy_matrix[1][3], rpy_matrix[2][3] = x, y, z
    rpy_matrix[3][0] = rpy_matrix[3][1] = rpy_matrix[3][2] = 0
    rpy_matrix[3][3] = 1
    return rpy_matrix

def cyl_rpy_matrix_creation(phi_a = 90.0, phi_o = 90.0, phi_n = 90.0, r = 0.0, alpha = 0.0, l = 0.0):          # 2. Cylindrical - RPY
    x = r * m.cos(radians(alpha))
    y = r * m.sin(radians(alpha))
    return cart_rpy_matrix_creation(phi_a, phi_o, phi_n, x, y, l)

def sphr_rpy_matrix_creation(phi_a = 90.0, phi_o = 90.0, phi_n = 90.0, r = 0.0, beta = 0.0, gamma = 0.0):           # 3. Spherical - RPY
    x = r * m.sin(radians(beta)) * m.cos(radians(gamma))
    y = r * m.sin(radians(beta)) * m.sin(radians(gamma))
    z = r * m.cos(radians(beta))
    return cart_rpy_matrix_creation(phi_a, phi_o, phi_n, x, y, z)

def cart_euler_matrix_creation(phi = 90.0, theta = 90.0, shai = 90.0, x = 0.0, y = 0.0, z = 0.0):           # 4. Cartesian - Euler
    euler_matrix = [[0.0 for j in range(4)] for i in range(4)]
    euler_matrix[0][0] = m.cos(radians(phi)) * m.cos(radians(theta)) * m.cos(radians(shai)) - m.sin(radians(phi)) * m.sin(radians(shai))
    euler_matrix[0][1] = -m.cos(radians(phi)) * m.cos(radians(theta)) * m.sin(radians(shai)) - m.sin(radians(phi)) * m.cos(radians(shai))
    euler_matrix[0][2] = m.cos(radians(phi)) * m.sin(radians(theta))
    euler_matrix[1][0] = m.sin(radians(phi)) * m.cos(radians(theta)) * m.cos(radians(shai)) + m.cos(radians(phi)) * m.sin(radians(shai))
    euler_matrix[1][1] = -m.sin(radians(phi)) * m.cos(radians(theta)) * m.sin(radians(shai)) + m.cos(radians(phi)) * m.cos(radians(shai))
    euler_matrix[1][2] = m.sin(radians(phi)) * m.sin(radians(theta))
    euler_matrix[2][0] = -m.sin(radians(theta)) * m.cos(radians(shai))
    euler_matrix[2][1] = m.sin(radians(theta)) * m.sin(radians(shai))
    euler_matrix[2][2] = m.cos(radians(theta))
    euler_matrix[0][3], euler_matrix[1][3], euler_matrix[2][3] = x, y, z
    euler_matrix[3][0] = euler_matrix[3][1] = euler_matrix[3][2] = 0
    euler_matrix[3][3] = 1
    return euler_matrix

def cyl_euler_matrix_creation(phi = 90.0, theta = 90.0, shai = 90.0, r = 0.0, alpha = 0.0, l = 0.0):           # 5. Cylindrical - Euler
    x = r * m.cos(radians(alpha))
    y = r * m.sin(radians(alpha))
    return cart_euler_matrix_creation(phi, theta, shai, x, y, l)

def sphr_euler_matrix_creation(phi = 90.0, theta = 90.0, shai = 90.0, r = 0.0, beta = 0.0, gamma = 0.0):            # 6. Spherical - Euler
    x = r * m.sin(radians(beta)) * m.cos(radians(gamma))
    y = r * m.sin(radians(beta)) * m.sin(radians(gamma))
    z = r * m.cos(radians(beta))
    return cart_euler_matrix_creation(phi, theta, shai, x, y, z)


def f_transformation():
    try:
        while True:
            print("\n\n\'Forward Kinematics Operations - Simple Transformations\' : ")
            # print("\t1. Global Frame\n\t2. Local Frame\n\t3. Both Global and Local Frame\n\t4. Calculate and Display a HTM\n\t5 or q. Quit")
            print("\t\t1. w.r.t. Global Frame\n\t\t2. w.r.t. Local Frame\n\t\t3. w.r.t. Both Global and Local Frame\n\t\t4. Calculate and Display a HTM\n\t\t5. Find inverse of the HTM\n\t\t6. Back or Return\n\t\t7. Quit")
            sim_trans_choice = input("\nEnter the Frame of operation : ")

            if int(sim_trans_choice) == 1:
                no_of_operation = int(input("\nEnter the No. of Operations to be done : "))
                global_trans, I = ['' for i in range(no_of_operation)], identity_matrix(4)  # identity matrix
                g_choice = None
                print("\t\033[1mGlobal Operations : \033[0m")
                print("\t\tt. Trans(x,y,z)\n\t\trx. Rot(x, alpha)\n\t\try. Rot(y, beta)\n\t\trz. Rot(z, gamma)\n\t\tq. Quit\n")
                print("\tEnter the Operations in series (1 to 4) : ")
                for i in range(no_of_operation):
                    g_choice = input(f"\t\t\tEnter the Operation Code [{i + 1}] : ")
                    if g_choice.lower() == 'q': return
                    elif g_choice.lower() in ['t', 'rx', 'ry', 'rz']:
                        global_trans.append(g_choice)
                    else: print("\n\nTry Again...!\n\n"); line(2, 120, 2); f_position()

                global_trans = (global_trans[::-1])[:no_of_operation]  # for removing the zeroes in front of list
                # print(global_trans)
                for i in range(no_of_operation):
                    if global_trans[i].lower() == 't':  # Trans(x,y,z)
                        x, y, z = (float(input("\nEnter the distance traveled in \'X\' direction : ")),
                                   float(input("Enter the distance traveled in \'Y\' direction : ")),
                                   float(input("Enter the distance traveled in \'Z\' direction : "))); T = trans(x, y, z); global_trans[i] = T
                        # print(f"\n\nThe Transition matrix, Trans({x},{y},{z}) :\n")
                        # display_matrix(T)

                    elif global_trans[i].lower() == 'rx':  # Rot(x,x_alpha)
                        alpha = float(input("\nEnter the angle rotated along \'x\' axis (in degrees) : ")); rx = rot_x(alpha); global_trans[i] = rx
                        # print(f"\n\nThe Rotational matrix, R(x, {alpha}) :\n")
                        # display_matrix(rx)

                    elif global_trans[i].lower() == 'ry':  # Rot(y,y_beta)
                        beta = float(input("\nEnter the angle rotated along \'y\' axis (in degrees) : ")); ry = rot_y(beta); global_trans[i] = ry
                        # print(f"\n\nThe Rotational matrix, R(y, {beta}) :\n")
                        # display_matrix(ry)

                    elif global_trans[i].lower() == 'rz':  # Rot(z,z_gamma)
                        gamma = float(input("\nEnter the angle rotated along \'z\' axis (in degrees) : ")); rz = rot_z(gamma); global_trans[i] = rz
                        # print(f"\n\nThe Rotational matrix, R(z, {gamma}) :\n", )
                        # display_matrix(rz)

                    else:
                        line(3, 120, 3); print("OOPS...!, You have entered an invalid input to Program. Try Again...!")
                        return

                # for i in range(len(global_trans)):            # to print all operations
                #     print("*"*50)
                #     display_matrix(global_trans[i])
                #     print("*" * 50)

                print("\n\t\t\033[1mSelect the Mode of Resulting Matrix :\033[0m")
                print("\t\t\t1. New Location of Point\n\t\t\t2. New Location of Frame\n")
                result_mode = int(input("\t\tEnter the choice (1 to 2) : "))

                if result_mode == 1:
                    T_matrix = ordered_matrix_multiplication(global_trans)
                    print("\n\nNow give the Location of P_noa point : ")
                    p_n = float(input("\tEnter the \'n\' coordinate, P_n : "))
                    p_o = float(input("\tEnter the \'o\' coordinate, P_o : "))
                    p_a = float(input("\tEnter the \'a\' coordinate, P_a : "))
                    p_noa = [[0 for j in range(1)] for i in range(4)]
                    p_noa[0][0], p_noa[1][0], p_noa[2][0], p_noa[3][0] = p_n, p_o, p_a, 1
                    p_xyz = matrix_multiplication(T_matrix, p_noa)
                    print("\n\n\033[1mThe Location of point P_xyz : \033[0m\n")
                    display_matrix(p_xyz); print()
                elif result_mode == 2:
                    F_old = identity_matrix(4)  # identity matrix
                    print("\n\n\033[1mEnter the Old Frame's Location [F_old] :\033[0m\n")
                    for i in range(4):
                        for j in range(4):
                            num = float(input(f"\t\t\tEnter the Element \033[1ma[{i + 1}][{j + 1}]\033[0m : "));
                            F_old[i][j] = num
                    global_trans = global_trans[::-1]
                    global_trans.append(" ")  # for inserting 'I' matrix
                    global_trans[-1] = F_old

                    F_new = ordered_matrix_multiplication(global_trans)
                    print("\n\n\033[1mThe Location of Frame F_xyz : \033[0m\n")
                    display_matrix(F_new); print()

            elif int(sim_trans_choice) == 2:
                no_of_operation = int(input("\nEnter the No. of Operations to be done : "))
                local_trans = ['' for i in range(no_of_operation)]
                l_choice = None
                print("\tLocal Operations : ")
                print("\t\tt. Trans(n,o,a)\n\t\trn. Rot(n, alpha)\n\t\tro. Rot(o, beta)\n\t\tra. Rot(a, gamma)\n\t\tq. Quit\n")
                print("\tEnter the Operations in series (1 to 4) : ")
                for i in range(no_of_operation):
                    l_choice = (input(f"\t\t\tEnter the Operation Code [{i + 1}] : "))
                    if l_choice.lower() == 'q':
                        exit()
                    else:
                        local_trans.append(l_choice)
                local_trans = (local_trans[:])[no_of_operation:]  # for removing the zeroes in front of list
                # print("The order of Operation that You have entered : "); for i in local_trans:  print(i)

                for i in range(no_of_operation):
                    if local_trans[i].lower() == 't':  # Trans(x,y,z)
                        n, o, a = (float(input("\nEnter the distance traveled in \'n\' direction : ")),
                                   float(input("Enter the distance traveled in \'o\' direction : ")),
                                   float(input("Enter the distance traveled in \'a\' direction : "))); T = trans(n, o, a); local_trans[i] = T
                        # print(f"\n\nThe Transition matrix, Trans({n},{o},{a}) :\n")
                        # display_matrix(T)

                    elif local_trans[i].lower() == 'rn':  # Rot(n,n_alpha)
                        alpha = float(input("\nEnter the angle rotated along \'n\' axis (in degrees) : ")); rn = rot_n(alpha); local_trans[i] = rn
                        # print(f"\n\nThe Rotational matrix, R(n, {alpha}) :\n")
                        # display_matrix(rn)

                    elif local_trans[i].lower() == 'ro':  # Rot(o,o_beta)
                        beta = float(input("\nEnter the angle rotated along \'o\' axis (in degrees) : ")); ro = rot_o(beta); local_trans[i] = ro
                        # print(f"\n\nThe Rotational matrix, R(o, {beta}) :\n")
                        # display_matrix(ro)

                    elif local_trans[i].lower() == 'ra':  # Rot(a,a_gamma)
                        gamma = float(input("\nEnter the angle rotated along \'a\' axis (in degrees) : ")); ra = rot_a(gamma); local_trans[i] = ra
                        # print(f"\n\nThe Rotational matrix, R(a, {gamma}) :\n", )
                        # display_matrix(ra)

                    else:
                        print("\nEnter correct option...!\n")
                        continue

                # for i in range(len(local_trans)):         # to print all operations
                #     print("*" * 50)
                #     display_matrix(local_trans[i])
                #     print("*" * 50)

                print("\n\t\t\033[1mSelect the Mode of Resulting Matrix :\033[0m")
                print("\t\t\t1. New Location of Point\n\t\t\t2. New Location of Frame\n")
                result_mode = int(input("\t\tEnter the choice (1 to 2) : "))

                if result_mode == 1:
                    T_matrix = ordered_matrix_multiplication(local_trans)
                    print("\n\nNow give the Location of P_noa point : ")
                    p_n = float(input("\tEnter the \'n\' coordinate, P_n : "))
                    p_o = float(input("\tEnter the \'o\' coordinate, P_o : "))
                    p_a = float(input("\tEnter the \'a\' coordinate, P_a : "))
                    p_noa = [[0 for j in range(1)] for i in range(4)]
                    p_noa[0][0], p_noa[1][0], p_noa[2][0], p_noa[3][0] = p_n, p_o, p_a, 1
                    p_xyz = matrix_multiplication(T_matrix, p_noa)
                    print("\n\n\033[1mThe Location of point P_xyz : \033[0m\n")
                    display_matrix(p_xyz); print()
                elif result_mode == 2:
                    F_old = identity_matrix(4)  # identity matrix
                    print("\n\n\033[1mEnter the Old Frame's Location [F_old] :\033[0m\n")
                    for i in range(4):
                        for j in range(4):
                            num = float(input(f"\t\t\tEnter the Element \033[1ma[{i + 1}][{j + 1}]\033[0m : "));
                            F_old[i][j] = num
                    local_trans.append(" ")  # for inserting 'I' matrix
                    local_trans[-1] = F_old

                    F_new = ordered_matrix_multiplication(local_trans)
                    print("\n\n\033[1mThe Location of Frame F_xyz : \033[0m\n")
                    display_matrix(F_new); print()

            elif int(sim_trans_choice) == 3:
                no_of_operation = int(input("\nEnter the No. of Operations to be done : "))
                common_trans, global_trans, local_trans = ['' for i in range(no_of_operation)], [], []

                # global frame
                choice = None
                print("\tOverall Forward Kinematics Operations : ")
                print("\t\tGlobal Operations : ")
                print("\t\t\t\t\ttg. Trans(x,y,z)\n\t\t\t\t\trx. Rot(x, alpha)\n\t\t\t\t\try. Rot(y, beta)\n\t\t\t\t\trz. Rot(z, gamma)")
                print("\t\tLocal Operations : ")
                print("\t\t\t\t\ttl. Trans(n,o,a)\n\t\t\t\t\trn. Rot(n, alpha)\n\t\t\t\t\tro. Rot(o, beta)\n\t\t\t\t\tra. Rot(a, gamma)\n\t\t\t\t\tq. Quit\n")
                print("\tEnter the Operations : ")
                for i in range(no_of_operation):
                    choice = (input(f"\t\t\tEnter the Operation Code [{i + 1}] : "))
                    if  choice.lower() == 'q':
                        exit()
                    else:  common_trans.append(choice)

                common_trans = common_trans[no_of_operation:]  # to remove the zeros
                print("The order of Operation that You have entered : ", common_trans)

                for i in range(no_of_operation):
                    if common_trans[i].lower() == 'tg':  # Trans(x,y,z)
                        x, y, z = (float(input("\nEnter the distance traveled in \'X\' direction : ")),
                                   float(input("Enter the distance traveled in \'Y\' direction : ")),
                                   float(input("Enter the distance traveled in \'Z\' direction : "))); T = trans(x, y, z); global_trans.append(T)
                        # print(f"\n\nThe Transition matrix, Trans({x},{y},{z}) :\n")
                        # display_matrix(T)

                    elif common_trans[i].lower() == 'rx':  # Rot(x,x_alpha)
                        alpha = float(input("\nEnter the angle rotated along \'x\' axis (in degrees) : ")); rx = rot_x(alpha); global_trans.append(rx)
                        # print(f"\n\nThe Rotational matrix, R(x, {alpha}) :\n")
                        # display_matrix(rx)

                    elif common_trans[i].lower() == 'ry':  # Rot(y,y_beta)
                        beta = float(input("\nEnter the angle rotated along \'y\' axis (in degrees) : ")); ry = rot_y(beta); global_trans.append(ry)
                        # print(f"\n\nThe Rotational matrix, R(y, {beta}) :\n")
                        # display_matrix(ry)

                    elif common_trans[i].lower() == 'rz':  # Rot(z,z_gamma)
                        gamma = float(input("\nEnter the angle rotated along \'z\' axis (in degrees) : ")); rz = rot_z(gamma); global_trans.append(rz)
                        # print(f"\n\nThe Rotational matrix, R(z, {gamma}) :\n", )
                        # display_matrix(rz)

                    elif common_trans[i].lower() == 'tl':  # Trans(x,y,z)
                        n, o, a = (float(input("\nEnter the distance traveled in \'n\' direction : ")),
                                   float(input("Enter the distance traveled in \'o\' direction : ")),
                                   float(input("Enter the distance traveled in \'a\' direction : "))); T = trans(n, o, a); local_trans.append(T)
                        # print(f"\n\nThe Transition matrix, Trans({n},{o},{a}) :\n")
                        # display_matrix(T)

                    elif common_trans[i].lower() == 'rn':  # Rot(n,n_alpha)
                        alpha = float(input("\nEnter the angle rotated along \'n\' axis (in degrees) : ")); rn = rot_n(alpha); local_trans.append(rn)
                        # print(f"\n\nThe Rotational matrix, R(n, {alpha}) :\n")
                        # display_matrix(rn)

                    elif common_trans[i].lower() == 'ro':  # Rot(o,o_beta)
                        beta = float(input("\nEnter the angle rotated along \'o\' axis (in degrees) : ")); ro = rot_o(beta); local_trans.append(ro)
                        # print(f"\n\nThe Rotational matrix, R(o, {beta}) :\n")
                        # display_matrix(ro)

                    elif common_trans[i].lower() == 'ra':  # Rot(a,a_gamma)
                        gamma = float(input("\nEnter the angle rotated along \'a\' axis (in degrees) : ")); ra = rot_a(gamma); local_trans.append(ra)
                        # print(f"\n\nThe Rotational matrix, R(a, {gamma}) :\n", )
                        # display_matrix(ra)

                    else:  print("\n\nEnter correct option...!\n")

                global_trans = global_trans[::-1]
                print("\n\t\t\033[1mSelect the Mode of Resulting Matrix :\033[0m")
                print("\t\t\t1. New Location of Point\n\t\t\t2. New Location of Frame\n")
                result_mode = int(input("\t\tEnter the choice (1 to 2) : "))

                if result_mode == 1:
                    coincide = input("Say whether the Two frames Coincide each other [yes / no] ? : ")
                    if coincide.lower() == 'no':
                        for i in range(4):
                            for j in range(4):
                                num = float(input(f"Enter the Element [{i}][{j}] : "));
                                I[i][j] = num
                    elif coincide.lower() == 'yes':
                        I = [[1, 0.0, 0.0, 0.0], [0.0, 1, 0.0, 0.0], [0.0, 0.0, 1, 0.0],
                             [0.0, 0.0, 0.0, 1]]  # identity matrix
                    else:
                        print("\n\nEnter Correct option (yes / no)...!\n\n")

                    global_trans.append(" ")  # for inserting 'I' matrix
                    global_trans[-1] = I

                    common_trans = global_trans + local_trans

                    T_matrix = ordered_matrix_multiplication(common_trans)
                    print("\n\nNow give the Location of P_noa point : ")
                    p_n = float(input("\tEnter the \'n\' coordinate, P_n : "))
                    p_o = float(input("\tEnter the \'o\' coordinate, P_o : "))
                    p_a = float(input("\tEnter the \'a\' coordinate, P_a : "))
                    p_noa = [[0 for j in range(1)] for i in range(4)]
                    p_noa[0][0], p_noa[1][0], p_noa[2][0], p_noa[3][0] = p_n, p_o, p_a, 1
                    p_xyz = matrix_multiplication(T_matrix, p_noa)
                    print("\n\nThe Position of point P_xyz : \n")
                    display_matrix(p_xyz); print()
                elif result_mode == 2:
                    F_old = [[1, 0.0, 0.0, 0.0], [0.0, 1, 0.0, 0.0], [0.0, 0.0, 1, 0.0],
                         [0.0, 0.0, 0.0, 1]]  # identity matrix
                    print("Enter the Old Frame's Location [F_old] :\n")
                    for i in range(4):
                        for j in range(4):
                            num = float(input(f"\t\t\tEnter the Element [{i}][{j}] : "));
                            F_old[i][j] = num
                    global_trans.append(" ")  # for inserting 'I' matrix
                    global_trans[-1] = F_old

                    common_trans = global_trans + local_trans

                    F_new = ordered_matrix_multiplication(common_trans)

                    print("\n\nThe Location of simp_trans_choice F_xyz : \n")
                    display_matrix(F_new); print()

            elif int(sim_trans_choice) == 4:
                print("\t\t\033[1mGlobal Operations : \033[0m")
                print("\t\t\ttg. Trans(x,y,z)\n\t\t\trx. Rot(x, alpha)\n\t\t\try. Rot(y, beta)\n\t\t\trz. Rot(z, gamma)")
                print("\t\t\033[1mLocal Operations : \033[0m")
                print("\t\t\ttl. Trans(n,o,a)\n\t\t\trn. Rot(n, alpha)\n\t\t\tro. Rot(o, beta)\n\t\t\tra. Rot(a, gamma)\n\t\t\tq. Quit\n")
                matrix_mode = input("Enter the Operation to get the Matrix of it : ")

                if matrix_mode.lower() == 'q': exit()

                if matrix_mode == 'tg':  # Trans(x,y,z)
                    x, y, z = (float(input("\nEnter the distance traveled in \'X\' direction : ")), float(input("Enter the distance traveled in \'Y\' direction : ")), float(input("Enter the distance traveled in \'Z\' direction : "))); T = trans(x, y, z); display_matrix(T)
                elif matrix_mode == 'rx':  # Rot(x,x_alpha)
                    alpha = float(input("\nEnter the angle rotated along \'x\' axis (in degrees) : ")); rx = rot_x(alpha); display_matrix(rx)
                elif matrix_mode == 'ry':  # Rot(y,y_beta)
                    beta = float(input("\nEnter the angle rotated along \'y\' axis (in degrees) : ")); ry = rot_y(beta); display_matrix(ry)
                elif matrix_mode == 'rz':  # Rot(z,z_gamma)
                    gamma = float(input("\nEnter the angle rotated along \'z\' axis (in degrees) : ")); rz = rot_z(gamma); display_matrix(rz)
                elif matrix_mode == 'tl':  # Trans(x,y,z)
                    n, o, a = (float(input("\nEnter the distance traveled in \'n\' direction : ")), float(input("Enter the distance traveled in \'o\' direction : ")), float(input("Enter the distance traveled in \'a\' direction : "))); t = trans(n, o, a); display_matrix(t)
                elif matrix_mode == 'rn':  # Rot(n,n_alpha)
                    alpha = float(input("\nEnter the angle rotated along \'n\' axis (in degrees) : ")); rn = rot_n(alpha); display_matrix(rn)
                elif matrix_mode == 'ro':  # Rot(o,o_beta)
                    beta = float(input("\nEnter the angle rotated along \'o\' axis (in degrees) : ")); ro = rot_o(beta); display_matrix(ro)
                elif matrix_mode == 'ra':  # Rot(a,a_gamma)
                    gamma = float(input("\nEnter the angle rotated along \'a\' axis (in degrees) : ")); ra = rot_a(gamma); display_matrix(ra)
                else:  print("\n\nEnter correct option...!\n")

            elif int(sim_trans_choice) == 5:
                print("\t\tInput mode :")
                print("\t\t\t1. Manual input of HTM\n\t\t\t2. Operational input of HTM")
                inverse_choice = int(input("\t\tEnter the Choice : "))
                matrix_to_inverse = list()

                if inverse_choice == 1:
                    matrix_to_inverse = matrix_creation(4, 4)
                    inverse = inverse_htm_matrix(matrix_to_inverse)
                    print("\n\n\033[1mThe Inverse of matrix : \033[0m")
                    display_matrix(inverse)
                elif inverse_choice == 2:
                    print("\n\t\t\033[1mGlobal Operations : \033[0m")
                    print("\t\t\ttg. Trans(x,y,z)\n\t\t\trx. Rot(x, alpha)\n\t\t\try. Rot(y, beta)\n\t\t\trz. Rot(z, gamma)")
                    print("\t\t\033[1mLocal Operations : \033[0m")
                    print("\t\t\ttl. Trans(n,o,a)\n\t\t\trn. Rot(n, alpha)\n\t\t\tro. Rot(o, beta)\n\t\t\tra. Rot(a, gamma)\n\t\t\tq. Quit\n")
                    matrix_mode = input("Enter the Operation to get the Matrix of it : ")

                    if matrix_mode.lower() == 'q': exit()
                    if matrix_mode == 'tg':  # Trans(x,y,z)
                        x, y, z = (float(input("\nEnter the distance traveled in \'X\' direction : ")), float(input("Enter the distance traveled in \'Y\' direction : ")), float(input("Enter the distance traveled in \'Z\' direction : "))); T = trans(x, y, z);matrix_to_inverse = T
                    elif matrix_mode == 'rx':  # Rot(x,x_alpha)
                        alpha = float(input("\nEnter the angle rotated along \'x\' axis (in degrees) : ")); rx = rot_x(alpha); matrix_to_inverse = rx; print(f"\n\nThe Inverse of Rot(x, {alpha}) matrix : ")
                    elif matrix_mode == 'ry':  # Rot(y,y_beta)
                        beta = float(input("\nEnter the angle rotated along \'y\' axis (in degrees) : ")); ry = rot_y(beta); matrix_to_inverse = ry; print(f"\n\nThe Inverse of Rot(y, {beta}) matrix : ")
                    elif matrix_mode == 'rz':  # Rot(z,z_gamma)
                        gamma = float(input("\nEnter the angle rotated along \'z\' axis (in degrees) : ")); rz = rot_z(gamma); matrix_to_inverse = rz; print(f"\n\nThe Inverse of Rot(z, {gamma}) matrix : ")
                    elif matrix_mode == 'tl':  # Trans(x,y,z)
                        n, o, a = (float(input("\nEnter the distance traveled in \'n\' direction : ")), float(input("Enter the distance traveled in \'o\' direction : ")), float(input("Enter the distance traveled in \'a\' direction : ")));t = trans(n, o, a);matrix_to_inverse = t
                    elif matrix_mode == 'rn':  # Rot(n,n_alpha)
                        alpha = float(input("\nEnter the angle rotated along \'n\' axis (in degrees) : ")); rn = rot_n(alpha); matrix_to_inverse = rn; print(f"\n\nThe Inverse of Rot(x, {alpha}) matrix : ")
                    elif matrix_mode == 'ro':  # Rot(o,o_beta)
                        beta = float(input("\nEnter the angle rotated along \'o\' axis (in degrees) : ")); ro = rot_o(beta); matrix_to_inverse = ro; print(f"\n\nThe Inverse of Rot(y, {beta}) matrix : ")
                    elif matrix_mode == 'ra':  # Rot(a,a_gamma)
                        gamma = float(input("\nEnter the angle rotated along \'a\' axis (in degrees) : ")); ra = rot_a(gamma); matrix_to_inverse = ra; print(f"\n\nThe Inverse of Rot(z, {gamma}) matrix : ")
                    else:  print("\n\nEnter correct option...!\n")

                inverse = inverse_htm_matrix(matrix_to_inverse)
                print("\n\n\033[1mThe Inverse of matrix : \033[0m")
                display_matrix(inverse)

            elif int(sim_trans_choice) == 6: forward_kinematics()

            elif int(sim_trans_choice) == 7: exit()

            else:  print("\033[1mInvalid Option..!\033[0m\nTryAgain ...!"); f_transformation()
            line(2, 120, 2); f_transformation()
        return
    except (TypeError, EOFError, IndexError, NameError, ValueError):
        line(4, 120, 2); print("\033[1mSomething went wrong\nTry Again...!\033[0m"); line(2, 120, 4)
        forward_kinematics()

def f_position():
    while True:
        print("\n\n\033[1m\'Forward Kinematics Operations - Position\' : \033[0m")
        print("\t\t1. Find Cartesian Coordinate System Matrix\n\t\t2. Find Cylindrical Coordinate System Matrix\n\t\t3. Find Spherical Coordinate System Matrix\n\t\t4. Back or Return \n\t\t5. Quit")
        posi_choice = int(input("\nEnter the Frame of operation : "))

        if posi_choice == 1:
            print("\nInput Datas for \033[1mCartesian Coordinate System : \033[0m")
            x = float(input("\tEnter the length of \'x\' : "))
            y = float(input("\tEnter the length of \'y\' : "))
            z = float(input("\tEnter the length of \'z\' : "))
            t_cart = t_cartesian_matrix_creation(x, y, z)
            print("\n\033[1mThe Cartesian Coordinate System Matrix : \033[0m"); display_matrix(t_cart)

        elif posi_choice == 2:
            print("\nInput Datas for \033[1mCylindrical Coordinate System : \033[0m")
            r = float(input("\tEnter the length of \'r\' angle : "))
            alpha = float(input("\tEnter the value of \'alpha\' (ɑ) angle : "))
            l = float(input("\tEnter the length of \'l\' angle : "))
            t_cyl = t_cylindrical_matrix_creation(r, alpha, l)
            print("\n\033[1mThe Cylindrical Coordinate System Matrix : \033[0m"); display_matrix(t_cyl)

        elif posi_choice == 3:
            print("\nInput Datas for \033[1mSpherical Coordinate System : \033[0m")
            r = float(input("\tEnter the length of \'l\' : "))
            beta = float(input("\tEnter the value of \'beta\' (ß) angle : "))
            gamma = float(input("\n\tEnter the value of \'alpha\' (ɑ) angle : "))
            t_sphr = t_spherical_matrix_creation(r, beta, gamma)
            print("\n\033[1mThe Spherical Coordinate System Matrix : \033[0m"); display_matrix(t_sphr)

        elif posi_choice == 4: forward_kinematics()
        elif posi_choice == 5:  exit()
        else: line(1, 120, 1); return
        line(2, 120, 2); f_position()
    return

def f_orientation():
    while True:
        print("\n\n\033[1m\'Forward Kinematics Operations - Orientation\' : \033[0m")
        print("\t\t1. Find Roll-Pitch-Yaw (RPY) Orientation Matrix\n\t\t2. Find Euler Angles Orientation Matrix\n\t\t3. Back or Return \n\t\t4. Quit")
        ori_choice = int(input("\nEnter the Frame of operation : "))

        if ori_choice == 1:
            print("\nInput Datas for \033[1mRoll-Pitch-Yaw (RPY) Orientation : \033[0m")
            phi_a = float(input("\tEnter the phi_a (∅ɑ) angle : "))
            phi_o = float(input("\tEnter the phi_o (∅ó) angle : "))
            phi_n = float(input("\tEnter the phi_n (∅ɳ) angle : "))
            rpy = rpy_matrix_creation(phi_a, phi_o, phi_n)
            print("\n\033[1mThe Roll-Pitch-Yaw (RPY) Orientation Matrix : \033[0m"); display_matrix(rpy)

        elif ori_choice == 2:
            print("\nInput Datas for \033[1mEuler Angles Orientation : \033[0m")
            phi = float(input("\tEnter the phi (∅) angle : "))
            shai = float(input("\tEnter the shai (⨚) angle : "))
            theta = float(input("\tEnter the theta (⊖) angle : "))
            euler = euler_matrix_creation(phi, shai, theta)
            print("\n\033[1mThe Euler Angles Orientation Matrix : \033[0m"); display_matrix(euler)

        elif ori_choice == 3: forward_kinematics()
        elif ori_choice == 4:  exit()
        else: line(1, 120, 1); return
        line(1, 120, 2); f_orientation()

    return

def f_posi_orien():
    while True:
        print("\n\n\033[1m\'Forward Kinematics Operations - Position and Orientation\' : \033[0m")
        print("-> \033[1mTo Find Coordinate_System - Orientation Configuration; \033[0m")
        print("\t\033[1mSelect the Configuration : \033[0m")
        print("\n\t\t\033[1mCoordinate Systems :\033[0m \n\t\t\t1. Cartesian Coordinate System\n\t\t\t2. Cylindrical Coordinate System\n\t\t\t3. Spherical Coordinate System")
        cor_sys = int(input("\nEnter the Coordinate System : "))
        print("\n\t\t\033[1mOrientation Method : \033[0m\n\t\t\t1. Roll Pitch Yaw (RPY) Orientation Method\n\t\t\t2. Euler Angles Orientation Method")
        ori_method = int(input("\nEnter the Orientation Method : "))

        print("\n\n")
        if cor_sys == 1 and ori_method == 1:
            print("\033[1m\'Cartesian-RPY Configuration\' : \033[0m")
            phi_a = float(input("\tEnter the value of \'phi_a\' (∅ɑ) : "))
            phi_o = float(input("\tEnter the value of \'phi_o\' (∅ó) : "))
            phi_n = float(input("\tEnter the value of \'phi_n\' (∅ɳ) : "))
            x = float(input("\tEnter the value of \'x\' : "))
            y = float(input("\tEnter the value of \'y\' : "))
            z = float(input("\tEnter the value of \'z\' : "))
            t_htm = cart_rpy_matrix_creation(phi_a, phi_o, phi_n, x, y, z)
            print("\n\n\033[1mThe Homogeneous Transformation Matrix for the Cartesian-RPY Configuration : \033[0m")
            display_matrix(t_htm)

        elif cor_sys == 2 and ori_method == 1:
            print("\033[1m\'Cylindrical-RPY Configuration\' : \033[0m")
            phi_a = float(input("\tEnter the value of \'phi_a\' (∅ɑ) : "))
            phi_o = float(input("\tEnter the value of \'phi_o\' (∅ó) : "))
            phi_n = float(input("\tEnter the value of \'phi_n\' (∅ɳ) : "))
            r = float(input("\tEnter the value of \'r\' : "))
            alpha = float(input("\tEnter the value of \'alpha\' (ɑ) : "))
            l = float(input("\tEnter the value of \'l\' : "))
            t_htm = cyl_rpy_matrix_creation(phi_a, phi_o, phi_n, r, alpha, l)
            print("\n\n\033[1mThe Homogeneous Transformation Matrix for the Cylindrical-RPY Configuration : \033[0m")
            display_matrix(t_htm)

        elif cor_sys == 3 and ori_method == 1:
            print("\033[1m\'Spherical-RPY Configuration\' : \033[0m")
            phi_a = float(input("\tEnter the value of \'phi_a\' (∅ɑ) : "))
            phi_o = float(input("\tEnter the value of \'phi_o\' (∅ó) : "))
            phi_n = float(input("\tEnter the value of \'phi_n\' (∅ɳ) : "))
            r = float(input("\tEnter the value of \'r\' : "))
            beta = float(input("\tEnter the value of \'beta\' (ß) : "))
            gamma = float(input("\tEnter the value of \'gamma\' (γ) : "))
            t_htm = sphr_rpy_matrix_creation(phi_a, phi_o, phi_n, r, beta, gamma)
            print("\n\n\033[1mThe Homogeneous Transformation Matrix for the Spherical-RPY Configuration : \033[0m")
            display_matrix(t_htm)

        elif cor_sys == 1 and ori_method == 2:
            print("\033[1m\'Cartesian-Euler Configuration\' : \033[0m")
            phi = float(input("\tEnter the value of \'phi\' (∅) : "))
            theta = float(input("\tEnter the value of \'theta\' (⊖) : "))
            shai = float(input("\tEnter the value of \'shai\' (⨚) : "))
            x = float(input("\tEnter the value of \'x\' : "))
            y = float(input("\tEnter the value of \'y\' : "))
            z = float(input("\tEnter the value of \'z\' : "))
            t_htm = cart_euler_matrix_creation(phi, theta, shai, x, y, z)
            print("\n\n\033[1mThe Homogeneous Transformation Matrix for the Cartesian-Euler Configuration : \033[0m")
            display_matrix(t_htm)

        elif cor_sys == 2 and ori_method == 2:
            print("\033[1m\'Cylindrical-Euler Configuration\' : \033[0m")
            phi = float(input("\tEnter the value of \'phi\' (∅) : "))
            theta = float(input("\tEnter the value of \'theta\' (⊖) : "))
            shai = float(input("\tEnter the value of \'shai\' (⨚) : "))
            r = float(input("\tEnter the value of \'r\' : "))
            alpha = float(input("\tEnter the value of \'alpha\' (ɑ) : "))
            l = float(input("\tEnter the value of \'l\' : "))
            t_htm = cyl_euler_matrix_creation(phi, theta, shai, r, alpha, l)
            print("\n\n\033[1mThe Homogeneous Transformation Matrix for the Cylindrical-Euler Configuration : \033[0m")
            display_matrix(t_htm)

        elif cor_sys == 3 and ori_method == 2:
            print("\033[1m\'Spherical-Euler Configuration\' : \033[0m")
            phi = float(input("\tEnter the value of \'phi\' (∅) : "))
            theta = float(input("\tEnter the value of \'theta\' (⊖) : "))
            shai = float(input("\tEnter the value of \'shai\' (⨚) : "))
            r = float(input("\tEnter the value of \'r\' : "))
            beta = float(input("\tEnter the value of \'beta\' (ß) : "))
            gamma = float(input("\tEnter the value of \'gamma\' (γ) : "))
            t_htm = sphr_euler_matrix_creation(phi, theta, shai, r, beta, gamma)
            print("\n\n\033[1mThe Homogeneous Transformation Matrix for the Spherical-Euler Configuration : \033[0m")
            display_matrix(t_htm)

        else:
            line(4, 120, 2); print("Invalid Option...!\nTry Again...!"); line(2, 120, 4)
            f_posi_orien()
        line(2, 120, 2); f_posi_orien()
    return

def forward_kinematics():
    while True:
        print("\n\n\033[1mForward Kinematics Splits into :\033[0m \n\t\tt. Basic Transformations\n\t\tp. Position\n\t\to. Orientation\n\t\tpo. Position and Orientation\n\t\tb. Back or Return\n\t\tq. Quit")
        f_part_choice = input("\nEnter the Choice : ")

        if f_part_choice.lower() == 't': f_transformation()
        elif f_part_choice.lower() == 'p': f_position()
        elif f_part_choice.lower() == 'o': f_orientation()
        elif f_part_choice.lower() == 'po': f_posi_orien()
        elif f_part_choice.lower() == 'b': forward_inverse_operations()
        elif f_part_choice.lower() == 'q': exit()
        else: line(4, 120, 2); print("Invalid Option...!"); forward_kinematics()
    return

def inverse_kinematics():
    while True:
        print("\n\n\033[1mInverse Kinematics Operations :\033[0m")
        print("\tFind Parameters from : ")
        print("\t\t1. Coordinate System\n\t\t2. Roll Pitch Yaw Method\n\t\t3. Euler Angles Method\n\t\t4. Back or Return")
        method_choice = int(input("\nEnter the Method : "))

        if method_choice == 1:
            print("\n\t\t\033[1mCoordinate Systems\033[0m : ")
            print("\t\t\t1. Cartesian Coordinate System\n\t\t\t2. Cylindrical Coordinate System\n\t\t\t3. Spherical Coordinate System\n\t\t\t4. Back or Return\n\t\t\t5. Quit\n")
            cs_choice = int(input("Enter the Coordinate System : "))
            if cs_choice == 1: T_cs = matrix_creation(4, 4); parameters_from_t_cartesian(T_cs)
            elif cs_choice == 2: T_cs = matrix_creation(4, 4); parameters_from_t_cylindrical(T_cs)
            elif cs_choice == 3: T_cs = matrix_creation(4, 4); parameters_from_t_spherical(T_cs)
            elif cs_choice == 4: inverse_kinematics()
            elif cs_choice == 5: exit()
            else: print("\n\n\033[1mInvalid Option, Enter correct Coordinate System....!\033[0m\n\n\n"); inverse_kinematics()

        elif method_choice == 2: T_rpy = matrix_creation(4, 4);  parameters_from_rpy_method(T_rpy)
        elif method_choice == 3: T_euler = matrix_creation(4, 4);  parameters_from_euler_method(T_euler)
        elif method_choice == 4: forward_inverse_operations()
        else: line(4, 120, 2); print("\033[1mInvalid Option...!\033[0m"); inverse_kinematics()

        line(no_of_stars = 120, lower_space = 1); inverse_kinematics()
    return


def transform_global_frame():
    pass
def transform_local_frame():
    pass
def transform_both_global_local_frame():
    pass

def forward_inverse_operations():
    try:
        while True:
            print("\n\n\033[1mRobot Kinematics Operations : \033[0m")
            print("\t1. Forward Kinematics\n\t2. Inverse Kinematics\n\t3. Back or Return\n\t4. Quit")
            op_choice = int(input("\nEnter the Operation : "))

            if op_choice == 1: forward_kinematics()
            elif op_choice == 2: inverse_kinematics()
            elif op_choice == 3: main_func()
            elif op_choice == 4: exit()
            else:
                line(3, 120, 1); print("\033[1mEnter the correct Choice...!\033[0m"); line(1, 120, 3);  exit()
            line(2, 120, 2)
    except (TypeError, EOFError, IndexError, NameError, ValueError):
        line(4, 120, 2); print("\033[1mSomething went wrong\nTry Again...!\033[0m"); line(2, 120, 4)
        main_func()



def dh_trans_matrix_creation(theta, d, a, alpha):
    dh_Trans = np.array([
        [m.cos(radians(theta)), -m.sin(radians(theta)) * m.cos(radians(alpha)), m.sin(radians(theta)) * m.sin(radians(alpha)), a * m.cos(radians(theta))],
        [m.sin(radians(theta)), m.cos(radians(theta)) * m.cos(radians(alpha)), -m.cos(radians(theta)) * m.sin(radians(alpha)), a * m.sin(radians(theta))],
        [0,                     m.sin(radians(alpha)),                          m.cos(radians(alpha)),                          d],
        [0,                     0,                                              1,                                              0]
    ])
    return dh_Trans

def dh_forward_kinematics():
    try:
        while True:
            print("\n\033[1mSelect the Denavit-Hartenberg (Forward Kinematics) operation to work on : \033[0m")
            print("\t1. Find single Transformation Matrix (eg. ¹T₂)\n\t2. Find Total Transformation Matrix\n\t3. Display DH Table and Total Transformation Matrix\n\t4. Back or Return\n\t5. Exit")
            dh_choice = int(input("\nEnter the DH Operation : "))

            if dh_choice == 1:
                theta = float(input("\tEnter the value of \'theta\' (⊖) : "))
                d = float(input("\tEnter the value of \'distance of two normals\' (d) : "))
                a = float(input("\tEnter the value of \'length of common normal\' (a) : "))
                alpha = float(input("\tEnter the value of \'alpha\' (ɑ) : "))
                t = dh_trans_matrix_creation(theta, d, a, alpha)
                print("\n\n\033[1mThe DH Transformation Matrix : \033[0m");  display_matrix(t)

            elif dh_choice == 2:
                T, Parameters = list(), list()
                n_o_op = int(input("\n\nEnter the No. of operations to be performed : "))
                for i in range(n_o_op):
                    print(f"\n[ \033[1mDH Operation {i + 1}\033[0m ] : ", end='')
                    theta = float(input("Enter the value of \'theta\' (⊖) : "))
                    d = float(input("\t\t\t\t\t Enter the value of \'distance of two normals\' (d) : "))
                    a = float(input("\t\t\t\t\t Enter the value of \'length of common normal\' (a) : "))
                    alpha = float(input("\t\t\t\t\t Enter the value of \'alpha\' (ɑ) : "))
                    t = dh_trans_matrix_creation(theta, d, a, alpha);  T.append(t)
                dh_trans = ordered_matrix_multiplication(T)
                print("\n\n\033[1mThe Total Transformation Matrix (úTʜ) : \033[0m"); display_matrix(dh_trans)

            elif dh_choice == 3:
                T, Parameters = list(), list()
                n_o_op = int(input("\n\tEnter the No. of Rows in DH-Table : ")); print()
                for i in range(n_o_op):
                    print(f"\n[ \033[1mRow {i + 1}\033[0m ] : ", end='')
                    theta = float(input("Enter the value of \'theta\' (⊖) : "))
                    d = float(input("\t\t\tEnter the value of \'distance of two normals\' (d) : "))
                    a = float(input("\t\t\tEnter the value of \'length of common normal\' (a) : "))
                    alpha = float(input("\t\t\tEnter the value of \'alpha\' (ɑ) : "))
                    parameters = [theta, d, a, alpha];  Parameters.append(parameters)
                    t = dh_trans_matrix_creation(theta, d, a, alpha);  T.append(t)
                data = Parameters;  header = ["theta (⊖) ", "joint offset (d)", "length of link (a)", "alpha (ɑ) "]
                table(data, header)
                dh_trans = ordered_matrix_multiplication(T)
                print("\n\nThe \033[1mTotal Transformation Matrix\033[0m (úTʜ) : ");  display_matrix(dh_trans)

            elif dh_choice == 4:  dh_representation()
            elif dh_choice == 5:  exit()
            else:  line(3, 120, 1); print("Enter the correct Choice...!"); line(1, 120, 3);  exit()
            line(2, 120, 2)
    except (TypeError, EOFError, IndexError, NameError, ValueError):
        line(4, 120, 2); print("\033[1mSomething Went Wrong\033[0m...\nTry Again...!"); line(2, 120, 4)
        dh_representation()

def dh_inverse_kinematics():
    pass

def dh_representation():
    try:
        while True:
            print("\n\n\033[1mDenavit-Hartenberg Representation :\033[0m")
            print("\t1. Forward Kinematics in DH Representation\n\t2. Inverse Kinematics in DH Representation\n\t3. Back or Return\n\t4. Exit")
            dh_choice = int(input("\nEnter the DH Operation : "))

            if dh_choice == 1:  dh_forward_kinematics()
            elif dh_choice == 2:  dh_inverse_kinematics()
            elif dh_choice == 3:  print(); print(); main_func()
            elif dh_choice == 4:  exit()
            else:  line(3, 120, 1); print("Enter the correct Choice...!"); line(1, 120, 3);  exit()
            line(2, 120, 2)
    except (TypeError, EOFError, IndexError, NameError, ValueError):  main_func()

def main_func():
    while True:
        try:
            print("\n\033[1mRobot Kinematics :\033[0m")
            print("\t1. General Forward and Inverse Kinematics\n\t2. Denavit-Hartenberg (DH) Representation\n\t3. Exit")
            m_choice = int(input("\nEnter the Option : "))
            if m_choice == 1:  forward_inverse_operations()
            elif m_choice == 2:  dh_representation()
            elif m_choice == 3:  exit()
            else:  line(3, 120, 1); print("Enter the correct Choice...!"); line(1, 120, 3);  continue
            line(2, 120, 2)
        except (TypeError, EOFError, IndexError, NameError, ValueError):
            line(3, 120, 1); print("\033[1mSome Error Had occurred...!\033[0m\n\033[1mPlease Try again...!\033[0m"); line(1, 120, 3);  continue

# T = [[0.374, 0.234, 0.939, 5.67], [0.123, 0.902, -0.12, 3.20], [-0.844, 0.126, 0.129, 5], [0.0, 0.0, 0.0, 1.0]]
# T = [[0.233, 0.255, 0.939, 4.24], [0.113, 0.951, -0.287, 2.65], [-0.966, 0.173, 0.192, 6], [0.0, 0.0, 0.0, 1.0]]
# parameters_from_rpy_method(T)

# T = [[-0.167, -0.773, -0.612, 7], [0.932, 0.078, -0.354, 2], [0.321, -0.63, 0.707, 6], [0.0, 0.0, 0.0, 1.0]]
# parameters_from_euler_method(T)
# display_matrix(T)
# r = euler_matrix_creation(30, 63, -45)
# i = inverse_htm_matrix(rot_a(30.05))
# t = t_cartesian_matrix_creation(7, 2, 6)
# ma = matrix_multiplication(r, i)
# display_matrix(matrix_multiplication(t, ma))
# print("rpy - cart matrix :\n\n")
# res = cart_rpy_matrix_creation(198.2, 64.99, 27.46, 5.67, 3.2, 5)
# display_matrix(res)

# tr = trans(5.67, 3.20, 5)
# rpy1 = rpy_matrix_creation(18.2, 65, 27.45)
# rpy2 = matrix_multiplication(inverse_htm_matrix(rot_a(18.2)), rpy1)

# res = matrix_multiplication(tr, rpy1)
# display_matrix(res)

main_func()