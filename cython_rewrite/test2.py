from cube import RCube, F,R,B,L,U,D, F2,R2,B2,L2,U2,D2,Dp,Fp,Bp,Up,Lp,Rp

a = RCube()
#             R'  U2  B  L'  F  U'  B  D  F  U  D'  L  D2  F'  R  B'  D  F'  U'  B'  U  D'
for m in [Rp, U2, B, Lp, F, Up, B, D, F, U, Dp, L, D2, Fp, R, Bp, D, Fp, Up, Bp, U, Dp]:
    pass#a.apply_move(m)   

a.apply_move(F)
print(a)