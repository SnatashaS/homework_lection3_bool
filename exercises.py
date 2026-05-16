# ДЗ к лекции 3 (3.2, 3.4, 3.6, 3.8, 3.9, 3.13, 3.16, 3.30, 3.31)

#Number 3.2
X = False
Y = True
Z = False

X or Y => False or True = True
X and Y => False and True = False
X and Z => False and False = False

#Number 3.4
X = True
Y = True
Z = False

not X and Y => False and True = False
X or not Y => True or False = True
X or Y and Z => True or True and False => True and False = False #так как тут нет скобок, то выполняю действия по порядку (сперва или, потом и)

#Number 3.6
X = False
Y = False
Z = True

X or Y and not Z = False
X and not Y or Z = True
not X and not Y = True
X and (not Y or Z) = False
not(X and Z) or Y = True
X or (not(Y or Z)) = False

#Number 3.8
X = False
Y = True
Z = False

X and not(Z or Y) or not Z = True
not X or X and (Y or Z) = True
(X or Y and not Z) and Z = False

#Number 3.9
X = True
Y = False
Z = False

not X or not Y or not Z = True
(not X or not Y) and (X or Y) = True
X and Y or X and Z or not Z = True

#Number 3.13
# Вычислить значение логического выражения при всех возможных значениях логических величин X, Y и Z:
# а) не (X или не Y и Z);
# б) Y или (X и не Y или Z);
# в) не (не X и Y или Z).

# Первый вариант - если X = истина, Y = ложь и Z = ложь
not (X or not Y and Z) => not (True or True and False) => not (True and False) => not (False) => True
Y or (X and not Y or Z) => False or (True and True or False) => False or (True or False) => False or True => True
not (not X and Y or Z) => not (False and False or False) => not(False) => True

# Второй вариант - если X = истина, Y = истина и Z = ложь
not (X or not Y and Z) => not (True or not True and False) => not (True or False and False) => not (False) => True
Y or (X and not Y or Z) => True or (True and not True or False) => True or (True and False or False) => True or (False or False) => True
not (not X and Y or Z) => not (not True and True or False) => not (False and True or False) => not (False or False) => True

# Третий вариант - если X = истина, Y = истина и Z = истина
not (X or not Y and Z) => not (True or not True and True) => not (True or False and True) => not (True and True) => False
Y or (X and not Y or Z) => True or (True and not True or True) => True
not (not X and Y or Z) => not (not True and True or True) => not (False and True or True) => not (False or True) => not (True) => False

# Четвертый вариант - если X = ложь, Y = истина и Z = ложь
not (X or not Y and Z) => not (False or not True and False) => not (False and False) => True
Y or (X and not Y or Z) => True or (False and not True or False) => True or (False or False) => True
not (not X and Y or Z) => not (not False and True or False) => not (True or False) => not (True) => False

# Пятый вариант - если X = ложь, Y = истина и Z = истина
not (X or not Y and Z) => not (False or not True and True) => not (False or False and True) => not (False and True) => not (False) => True
Y or (X and not Y or Z) => True or (False and not True or True) => True
not (not X and Y or Z) => not (not False and True or True) => not (True or True) => False

# Шестой вариант - если X = ложь, Y = ложь и Z = истина
not (X or not Y and Z) => not (False or not False and True) => not (True and True) => False
Y or (X and not Y or Z) => False or (False and not False or True) => False or (False or True) => False or True => True
not (not X and Y or Z) => not (not False and False or True) => not (False or True) => False

# Седьмой вариант - если X = истина, Y = ложь и Z = истина
not (X or not Y and Z) => not (True or not False and True) => False
Y or (X and not Y or Z) => False or (True and not False or True) => True
not (not X and Y or Z) => not (not True and False or True) => not (False or True) => False

# Восьмой вариант - если X = ложь, Y = ложь и Z = ложь
not (X or not Y and Z) => not (False or not False and False) => not (True and False) => True
Y or (X and not Y or Z) => False or (False and not False or False) => False or (False or False) => False
not (not X and Y or Z) => not (not False and False or False) => not (False or False) => True



#Number 3.16
# Записать условие, которое является истинным, когда:
# а) каждое из чисел X и Y нечетное;

(X % 2 != 0) and (Y % 2 != 0)

# б) только одно из чисел X и Y меньше 20;

(X < 20 and Y >= 20) or (X >= 20 and Y < 20)

# в) хотя бы одно из чисел X и Y равно нулю;

(X == 0) or (Y == 0)

# г) каждое из чисел X, Y, Z отрицательное;

(X < 0) and (Y < 0) and (Z < 0)

# д) только одно из чисел X, Y и Z кратно пяти;

(X % 5 == 0 and Y % 5 != 0 and Z % 5 != 0) or (X % 5 != 0 and Y % 5 == 0 and Z % 5 != 0) or (X % 5 != 0 and Y % 5 != 0 and Z % 5 == 0)

# е) хотя бы одно из чисел X, Y, Z больше 100.

(X > 100) or (Y > 100) or (Z > 100)



#Number 3.30
# Записать условие, которое является истинным, когда:
# а) целое А кратно двум или трем;

(A % 2 == 0) or (A % 3 == 0)

# б) целое А не кратно трем и оканчивается нулем.

(A % 3 != 0) and (A % 10 == 0)



#Number 3.31
# Записать условие, которое является истинным, когда:
# а) целое N кратно пяти или семи;

(N % 5 == 0) or (N % 7 == 0)

# б) целое N кратно четырем и не оканчивается нулем.

(N % 4 == 0) and (N % 10 != 0)