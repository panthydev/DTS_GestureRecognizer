import pandas as pd
import re
from pprint import pprint

dataset = pd.read_csv("probabilities_OverfitNewTest.csv")
label = dataset["true"].values
letter_A = dataset["A"].values
letter_AE = dataset["AE"].values
letter_B = dataset["B"].values
letter_C = dataset["C"].values
letter_D = dataset["D"].values 
letter_E = dataset["E"].values 
letter_F = dataset["F"].values
letter_G = dataset["G"].values
letter_H = dataset["H"].values
letter_I = dataset["I"].values
letter_K = dataset["K"].values
letter_L = dataset["L"].values
letter_M = dataset["M"].values
letter_N = dataset["N"].values
letter_O = dataset["O"].values
letter_P = dataset["P"].values
letter_Q = dataset["Q"].values
letter_R = dataset["R"].values
letter_S = dataset["S"].values
letter_T = dataset["T"].values
letter_U = dataset["U"].values
letter_V = dataset["V"].values
letter_W = dataset["W"].values
letter_X = dataset["X"].values
letter_Y = dataset["Y"].values

list_A =[]
list_AE =[]
list_B =[]
list_C =[]
list_D =[]
list_E =[]
list_F =[]
list_G =[]
list_H =[]
list_I =[]
list_K =[]
list_L =[]
list_M =[]
list_N =[]
list_O =[]
list_P =[]
list_Q =[]
list_R =[]
list_S =[]
list_T =[]
list_U =[]
list_V =[]
list_W =[]
list_X =[]
list_Y =[]

for i in range(len(label)):
    if label[i] == "A":
        list_A.append(float(letter_A[i]))
    elif label[i] == "AE":
        list_AE.append(float(letter_AE[i]))
    elif label[i] == "B":
            list_B.append(float(letter_B[i]))
    elif label[i] == "C":
            list_C.append(float(letter_C[i]))
    elif label[i] == "D":
            list_D.append(float(letter_D[i]))
    elif label[i] == "E":
        list_E.append(float(letter_E[i]))
    elif label[i] == "F":
            list_F.append(float(letter_F[i]))
    elif label[i] == "G":
            list_G.append(float(letter_G[i]))
    elif label[i] == "H":
            list_H.append(float(letter_H[i]))
    elif label[i] == "I":
        list_I.append(float(letter_I[i]))
    elif label[i] == "K":
            list_K.append(float(letter_K[i]))
    elif label[i] == "L":
            list_L.append(float(letter_L[i]))
    elif label[i] == "M":
            list_M.append(float(letter_M[i]))
    elif label[i] == "N":
        list_N.append(float(letter_N[i]))
    elif label[i] == "O":
            list_O.append(float(letter_O[i]))
    elif label[i] == "P":
            list_P.append(float(letter_P[i]))
    elif label[i] == "Q":
            list_Q.append(float(letter_Q[i]))
    elif label[i] == "R":
            list_R.append(float(letter_R[i]))
    elif label[i] == "S":
            list_S.append(float(letter_S[i]))
    elif label[i] == "T":
        list_T.append(float(letter_T[i]))
    elif label[i] == "U":
            list_U.append(float(letter_U[i]))
    elif label[i] == "V":
            list_V.append(float(letter_V[i]))
    elif label[i] == "W":
            list_W.append(float(letter_W[i]))
    elif label[i] == "X":
        list_X.append(float(letter_X[i]))
    elif label[i] == "Y":
            list_Y.append(float(letter_Y[i]))

confidence_A = sum(list_A)/len(list_A)
confidence_AE = sum(list_AE)/len(list_AE)
confidence_B = sum(list_B)/len(list_B)
confidence_C = sum(list_C)/len(list_C)
confidence_D = sum(list_D)/len(list_D)
confidence_E = sum(list_E)/len(list_E)
confidence_F = sum(list_F)/len(list_F)
confidence_G = sum(list_G)/len(list_G)
confidence_H = sum(list_H)/len(list_H)
confidence_I = sum(list_I)/len(list_I)
confidence_K = sum(list_K)/len(list_K)
confidence_L = sum(list_L)/len(list_L)
confidence_M = sum(list_M)/len(list_M)
confidence_N = sum(list_N)/len(list_N)
confidence_O = sum(list_O)/len(list_O)
confidence_P = sum(list_P)/len(list_P)
confidence_Q = sum(list_Q)/len(list_Q)
confidence_R = sum(list_R)/len(list_R)
confidence_S = sum(list_S)/len(list_S)
confidence_T = sum(list_T)/len(list_T)
confidence_U = sum(list_U)/len(list_U)
confidence_V = sum(list_V)/len(list_V)
confidence_W = sum(list_W)/len(list_W)
confidence_X = sum(list_X)/len(list_X)
confidence_Y = sum(list_Y)/len(list_Y)

pprint(f"A: {confidence_A}")
pprint(f"AE: {confidence_AE}")
pprint(f"B: {confidence_B}")
pprint(f"C: {confidence_C}")
pprint(f"D: {confidence_D}")
pprint(f"E: {confidence_E}")
pprint(f"F: {confidence_F}")
pprint(f"G: {confidence_G}")
pprint(f"H: {confidence_H}")
pprint(f"I: {confidence_I}")
pprint(f"K: {confidence_K}")
pprint(f"L: {confidence_L}")
pprint(f"M: {confidence_M}")
pprint(f"N: {confidence_N}")
pprint(f"O: {confidence_O}")
pprint(f"P: {confidence_P}")
pprint(f"Q: {confidence_Q}")
pprint(f"R: {confidence_R}")
pprint(f"S: {confidence_S}")
pprint(f"T: {confidence_T}")
pprint(f"U: {confidence_U}")
pprint(f"V: {confidence_V}")
pprint(f"W: {confidence_W}")
pprint(f"X: {confidence_X}")
pprint(f"Y: {confidence_Y}")

macro_List = [confidence_A, confidence_AE, confidence_B, confidence_C, confidence_D, confidence_E, confidence_F, confidence_G, confidence_H, confidence_I, confidence_K, confidence_L, confidence_M, confidence_N, confidence_O, confidence_P, confidence_Q, confidence_R, confidence_S, confidence_T, confidence_U, confidence_V, confidence_W, confidence_X, confidence_Y]

pprint(f"Macro confidence: {sum(macro_List)/len(macro_List)}")