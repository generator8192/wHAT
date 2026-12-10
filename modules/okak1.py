def s1(a, b):
    c = a + b
    return(c)

def s2(c, a, f):
    if c > 0:
        f = c + a
    if a > 0:
        c = f + a
    return(c)

def s3(csea):
    if csea < 50 and csea > 0:
        csea = s1(csea, csea / 2)
    return(csea)

def s4(a, b):
    if b > 0:
        tmp1 = b - b / 2
        if a > 0:
            tmp2 = a + b
            okak = s2(a, tmp1, tmp2)
    if okak > 0:
        tmp4 = b + b
        tmp3 = s3(okak) + s1(a, tmp4)
    if tmp3 > 0:
        return(tmp3) 
        
