declaracionPrevia# char v1
char1 = '5'
v1 = char1
declaracion# int v2[20]
declaracionPrevia# int v3
int2 = 5
v3 = int2
declaracionPrevia# int v4[3]
int3 = 22
int4 = 10
int5 = 11
v4[0] = int3
v4[1] = int4
v4[2] = int5
declaracionPrevia# float v5
float6 = 3.14
v5 = float6
declaracionPrevia# float v6[3]
float7 = 9.5
float8 = 8.0
float9 = 7.25
v6[0] = float7
v6[1] = float8
v6[2] = float9
declaracionPrevia# bool v7
bool10 = true
v7 = bool10
declaracionPrevia# string v8
string11 = "hola"
v8 = string11
goto void$principal

int$f:
int12 = 1
return int12
int$f$final

int$suma:
param_int v9
param_int v10
declaracionPrevia# int v11
int13 = v9
int14 = v10
int15 = int13 + int14
int16 = 2
int17 = int15 * int16
v11 = int17
int18 = v11
int19 = v9
int20 = v10
int21 = int19 // int20
int22 = int18 - int21
v11 = int22
int23 = v11
int24 = 3
int25 = int23 mod int24
v11 = int25
int26 = v11
int27 = 2
int28 = 3
int29 = int27 pot int28
int30 = int26 + int29
v11 = int30
int31 = v11
return int31
int$suma$final

float$promedio:
param_float v12
param_float v13
declaracionPrevia# float v14
float32 = v12
float33 = v13
float34 = float32 + float33
v14 = float34
float35 = v14
float36 = 2.0
float37 = float35 / float36
return float37
float$promedio$final

char$inicial:
param_char v15
param_bool v16
bool38 = v16
if bool38 goto inicial$if$1$bloque1
goto inicial$if$1$siguiente1

inicial$if$1$bloque1:
char39 = 'A'
return char39

inicial$if$1$siguiente1:

inicial$if$1$final:
char40 = v15
return char40
char$inicial$final

bool$distintos:
param_int v17
param_int v18
int41 = v17
int42 = v18
bool43 = int41 != int42
return bool43
bool$distintos$final

bool$_funcionInt_:
declaracionPrevia# bool v19
bool44 = true
int45 = 12
int46 = 34
int47 = 35
int48 = int46 + int47
bool49 = int45 >= int48
bool50 = not bool49
bool51 = bool44 and bool50
v19 = bool51

_funcionInt_$while$2$condicion:
bool52 = true
if bool52 goto _funcionInt_$while$2$bloque
goto _funcionInt_$while$2$final

_funcionInt_$while$2$bloque:
int53 = v3
write int53
goto _funcionInt_$while$2$final
goto _funcionInt_$while$2$condicion

_funcionInt_$while$2$final:
bool54 = true
return bool54
bool$_funcionInt_$final

void$principal:
declaracionPrevia# int v20
int55 = 10
v20 = int55
int56 = 22
int57 = 45
bool58 = int56 < int57
int59 = v20
int60 = 5
int61 = 6
int62 = int60 // int61
bool63 = int59 > int62
bool64 = bool58 and bool63
if bool64 goto principal$if$3$bloque1
goto principal$if$3$siguiente1

principal$if$3$bloque1:
declaracion# int v21
declaracionPrevia# char v22
char65 = 'a'
v22 = char65
goto principal$if$3$final

principal$if$3$siguiente1:
bool66 = true
bool67 = false
bool68 = bool66 and bool67
bool69 = true
bool70 = bool68 or bool69
if bool70 goto principal$if$3$bloque2
goto principal$if$3$siguiente2

principal$if$3$bloque2:
declaracion# int v23
goto principal$if$3$final

principal$if$3$siguiente2:
declaracion# int v24
declaracionPrevia# string v25
string71 = "sdff"
v25 = string71

principal$if$3$final:
declaracion# int v26
declaracionPrevia# int v27[3]
int72 = 22
int73 = 10
int74 = 11
v27[0] = int72
v27[1] = int73
v27[2] = int74

principal$for$4$inicializacion:
int75 = 0
v26 = int75

principal$for$4$condicion:
goto principal$for$4$bloque

principal$for$4$incremento:
int76 = v26
int77 = int76 + 1
v26 = int77
goto principal$for$4$condicion

principal$for$4$bloque:
string78 = "Hola mundo"
write string78
int79 = v26
int80 = 10
bool81 = int79 > int80
if bool81 goto principal$if$5$bloque1
goto principal$if$5$siguiente1

principal$if$5$bloque1:
int82 = v27[2]
int83 = 1
int84 = int82 + int83
v27[2] = int84
goto principal$for$4$final

principal$if$5$siguiente1:

principal$if$5$final:
goto principal$for$4$incremento

principal$for$4$final:
declaracionPrevia# int v28
int85 = call int$f, 0
v28 = int85
declaracionPrevia# int v29
int86 = 3
int87 = 4
param int86
param int87
int88 = call int$suma, 2
v29 = int88
int89 = v3
int90 = 2
param int89
param int90
int91 = call int$suma, 2
declaracionPrevia# float v30
float92 = 7.5
float93 = v5
param float92
param float93
float94 = call float$promedio, 2
v30 = float94
declaracionPrevia# char v31
char95 = v1
bool96 = v7
param char95
param bool96
char97 = call char$inicial, 2
v31 = char97
declaracionPrevia# bool v32
int98 = v29
int99 = 7
param int98
param int99
bool100 = call bool$distintos, 2
v32 = bool100
declaracionPrevia# bool v33
bool101 = call bool$_funcionInt_, 0
v33 = bool101
read v20
read v31
read v2[0]
int102 = v29
write int102
float103 = v30
write float103
string104 = v8
write string104
int105 = -5
write int105
declaracionPrevia# int v34
int106 = 3
v34 = int106

principal$while$6$condicion:
int107 = v34
int108 = 0
bool109 = int107 > int108
if bool109 goto principal$while$6$bloque
goto principal$while$6$final

principal$while$6$bloque:
int110 = v34
int111 = 3
bool112 = int110 == int111
if bool112 goto principal$if$7$bloque1
goto principal$if$7$siguiente1

principal$if$7$bloque1:
string113 = "tres"
write string113
goto principal$if$7$final

principal$if$7$siguiente1:
int114 = v34
int115 = 2
bool116 = int114 == int115
if bool116 goto principal$if$7$bloque2
goto principal$if$7$siguiente2

principal$if$7$bloque2:
string117 = "dos"
write string117
goto principal$if$7$final

principal$if$7$siguiente2:
int118 = v34
int119 = 1
bool120 = int118 <= int119
if bool120 goto principal$if$7$bloque3
goto principal$if$7$siguiente3

principal$if$7$bloque3:
string121 = "uno"
write string121

principal$if$7$siguiente3:

principal$if$7$final:
int122 = v34
int123 = 1
int124 = int122 - int123
v34 = int124
goto principal$while$6$condicion

principal$while$6$final:
char125 = v31
char126 = 'A'
bool127 = char125 == char126
bool128 = not bool127
if bool128 goto principal$if$8$bloque1
goto principal$if$8$siguiente1

principal$if$8$bloque1:
string129 = "no es A"
write string129

principal$if$8$siguiente1:

principal$if$8$final:

principal$for$9$inicializacion:
declaracionPrevia# int v35
int130 = 0
v35 = int130

principal$for$9$condicion:
int131 = v35
int132 = 3
bool133 = int131 < int132
if bool133 goto principal$for$9$bloque
goto principal$for$9$final

principal$for$9$incremento:
int134 = v35
int135 = int134 + 1
v35 = int135
goto principal$for$9$condicion

principal$for$9$bloque:
int136 = v4[v35]
int137 = 2
int138 = int136 * int137
v4[v35] = int138
float139 = v6[v35]
float140 = 2.0
float141 = float139 / float140
v6[v35] = float141
int142 = v35
int143 = 1
int144 = int142 + int143
int145 = v4[v35]
v2[int144] = int145
goto principal$for$9$incremento

principal$for$9$final:
declaracion# int v36

principal$for$10$inicializacion:
int146 = 10
v36 = int146

principal$for$10$condicion:
int147 = v36
int148 = 0
bool149 = int147 >= int148
if bool149 goto principal$for$10$bloque
goto principal$for$10$final

principal$for$10$incremento:
int150 = v36
int151 = int150 - 1
v36 = int151
goto principal$for$10$condicion

principal$for$10$bloque:
int152 = v36
int153 = 5
bool154 = int152 < int153
bool155 = v7
bool156 = bool154 or bool155
if bool156 goto principal$if$11$bloque1
goto principal$if$11$siguiente1

principal$if$11$bloque1:

principal$while$12$condicion:
int157 = v36
int158 = 2
bool159 = int157 > int158
if bool159 goto principal$while$12$bloque
goto principal$while$12$final

principal$while$12$bloque:
int160 = v36
int161 = 1
int162 = int160 - int161
v36 = int162
goto principal$while$12$final
goto principal$while$12$condicion

principal$while$12$final:
goto principal$for$10$final

principal$if$11$siguiente1:

principal$if$11$final:
goto principal$for$10$incremento

principal$for$10$final:
return
void$principal$final
