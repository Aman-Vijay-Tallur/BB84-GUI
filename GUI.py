# -*- coding: utf-8 -*-
"""
Created on Sat Jun 28 11:28:22 2025

@author: AMAN TALLUR
"""


from tkinter import *
import time
def start():
    print("")
global c
c=1
def next():
    global c
    global n
    global alice_bases
    global alice_bits
    global alice_qubits
    global bob_bases
    global bob_qubits
    global data
    global datar
    global bob_bits
    global keybob
    global commonbases
    global key
    global word
    if(c==1):
        while(label1.winfo_y()>0):
            b1.config(state=DISABLED)
            label1.place(x=label1.winfo_x(),y=label1.winfo_y()-1)
            root.update()
            time.sleep(0.001)
        b1.config(state=ACTIVE)
        c=c+1
    elif(c==2):
        label2.place(x=0,y=150)
        c=c+1
    elif(c==3):
        label3.place(x=800,y=100)
        c=c+1               
    elif(c==4):
        label2.destroy()
        label3.destroy()
        c=c+1 
    elif(c==5):
        label4.place(x=0,y=100)
        label4.config(fg="red")
        label5.place(x=0,y=140)
        label5.config(fg="red")

        c=c+1
    elif(c==6):
        label6.config(fg="red")
        label6.place(x=380,y=250)
        c=c+1
    elif(c==7):
        label7.config(fg="red")
        label7.place(x=380,y=285)
        label8.config(fg="red")
        label8.place(x=380,y=320)
        label9.config(fg="red")
        label9.place(x=380,y=355)
        label10.config(fg="red")
        label10.place(x=380,y=390)
        c=c+1
    elif(c==8):
        label7.destroy()
        label8.destroy()
        label9.destroy()
        label10.destroy()
        label4.destroy()
        label5.destroy()
        label6.destroy()
        c=c+1
    elif(c==9):
        label11.place(x=0,y=200)
        c=c+1
    elif(c==10):
        label12.place(x=1000,y=200)
        c=c+1
    elif(c==11):
        label13.config(fg="red")
        label13.place(x=250,y=90)
        c=c+1
    elif(c==12):
        label14.place(x=250,y=250)
        label15.place(x=700,y=200)        
        c=c+1
    elif(c==13):
        b1.config(state=DISABLED)
        while(label14.winfo_x()<500):
            label14.place(x=label14.winfo_x()+5,y=label14.winfo_y())
            root.update()
            time.sleep(0.01)
        
        c=c+1
        label14.grid_forget()
        time.sleep(0.5)
        root.update()
        label14.place(x=800,y=250)
        root.update()
        time.sleep(0.5)
        label16.place(x=700,y=500)
        root.update()
        b1.config(state=ACTIVE)
        root.update()
    elif(c==14):
        label13.destroy()
        label14.destroy()
        label15.destroy()
        label16.destroy()
        c=c+1
    elif(c==15):
        label17.config(fg="red")
        label17.place(x=250,y=90)
        c=c+1
    elif(c==16):
        label18.place(x=250,y=250)
        label19.place(x=700,y=200)        
        c=c+1
    elif(c==17):
        b1.config(state=DISABLED)
        while(label18.winfo_x()<500):
            label18.place(x=label18.winfo_x()+5,y=label18.winfo_y())
            root.update()
            time.sleep(0.01)
        c=c+1
        
        label18.grid_forget()
        root.update()
        time.sleep(0.5)
        label18.place(x=800,y=250)
        root.update()
        time.sleep(0.5)
        label20.place(x=700,y=500)
        b1.config(state=ACTIVE)
        root.update()
    elif(c==18):
        label17.destroy()
        label18.destroy()
        label19.destroy()
        label20.destroy()
        c=c+1
    elif(c==19):
        label21.config(fg="red")
        label21.place(x=250,y=90)
        c=c+1
    elif(c==20):
        label22.place(x=250,y=250)
        label23.place(x=700,y=200)        
        c=c+1
    elif(c==21):
        b1.config(state=DISABLED)
        while(label22.winfo_x()<500):
            label22.place(x=label22.winfo_x()+5,y=label22.winfo_y())
            root.update()
            time.sleep(0.01)
        
        c=c+1
        label22.grid_forget()
        root.update()
        time.sleep(0.5)
        label22.place(x=800,y=250)
        root.update()
        time.sleep(0.5)
        label24.place(x=700,y=500)
        b1.config(state=ACTIVE)
        root.update()
    elif(c==22):
        label21.destroy()
        label22.destroy()
        label23.destroy()
        label24.destroy()
        c=c+1
    elif(c==23):
        label25.config(fg="red")
        label25.place(x=250,y=90)
        c=c+1
    elif(c==24):
        label26.place(x=250,y=250)
        label27.place(x=700,y=200)        
        c=c+1
    elif(c==25):
        b1.config(state=DISABLED)
        while(label26.winfo_x()<500):
            label26.place(x=label26.winfo_x()+5,y=label26.winfo_y())
            root.update()
            time.sleep(0.01)
        
        c=c+1
        label26.grid_forget()
        root.update()
        time.sleep(0.5)
        label26.place(x=800,y=250)
        root.update()
        time.sleep(0.5)
        label28.place(x=700,y=500)
        b1.config(state=ACTIVE)
        root.update()
    elif(c==26):
        label25.destroy()
        label26.destroy()
        label27.destroy()
        label28.destroy()
        c=c+1
    elif(c==27):
        label29.place(x=130,y=90)
        c=c+1
    elif(c==28):
        label30.place(x=250,y=250)
        label31.place(x=700,y=200)        
        c=c+1
    elif(c==29):
        b1.config(state=DISABLED)
        while(label30.winfo_x()<500):
            label30.place(x=label30.winfo_x()+5,y=label30.winfo_y())
            root.update()
            time.sleep(0.01)
        
        c=c+1
        time.sleep(0.1)
        label30.destroy()
        root.update()
        time.sleep(0.5)
        label34.place(x=800,y=250)
        label33.place(x=800,y=400)
        root.update()
        time.sleep(0.5)
        label32.place(x=670,y=630)
        b1.config(state=ACTIVE)
        root.update()
    elif(c==30):
        label29.destroy()
        label30.destroy()
        label31.destroy()
        label32.destroy()
        label33.destroy()
        label34.destroy()
        c=c+1
    elif(c==31):
        label35.place(x=130,y=90)
        c=c+1
    elif(c==32):
        label36.place(x=250,y=250)
        label37.place(x=700,y=200)        
        c=c+1
    elif(c==33):
        b1.config(state=DISABLED)
        while(label36.winfo_x()<500):
            label36.place(x=label36.winfo_x()+5,y=label36.winfo_y())
            root.update()
            time.sleep(0.01)
        
        c=c+1
        time.sleep(0.1)
        label36.destroy()
        root.update()
        time.sleep(0.5)
        label39.place(x=800,y=250)
        label40.place(x=800,y=430)
        root.update()
        time.sleep(0.5)
        label38.place(x=670,y=630)
        b1.config(state=ACTIVE)  
        root.update()
    elif(c==34):
        label35.destroy()
        label37.destroy()
        label38.destroy()
        label39.destroy()
        label40.destroy()
        c=c+1
    elif(c==35):
        l41.place(x=130,y=90)
        c=c+1
    elif(c==36):
        l42.place(x=250,y=250)
        l43.place(x=700,y=200)  
        c=c+1 
    elif(c==37):
        b1.config(state=DISABLED)
        while(l42.winfo_x()<500):
            l42.place(x=l42.winfo_x()+5,y=l42.winfo_y())
            root.update()
            time.sleep(0.01)
        
        c=c+1
        time.sleep(0.1)
        l42.destroy()
        root.update()
        time.sleep(0.5)
        l45.place(x=800,y=250)
        l46.place(x=800,y=410)
        root.update()
        time.sleep(0.5)
        l44.place(x=670,y=630)
        b1.config(state=ACTIVE)         
        root.update()
    elif(c==38):
        l41.destroy()
        l43.destroy()
        l44.destroy()
        l45.destroy()
        l46.destroy()
        c=c+1
    elif(c==39):
        l47.place(x=130,y=90)
        c=c+1
    elif(c==40):
        l48.place(x=250,y=250)
        l49.place(x=700,y=200)  
        c=c+1 
    elif(c==41):
        b1.config(state=DISABLED)
        while(l48.winfo_x()<500):
            l48.place(x=l48.winfo_x()+5,y=l48.winfo_y())
            root.update()
            time.sleep(0.01)
        
        c=c+1
        time.sleep(0.1)
        l48.destroy()
        root.update()
        time.sleep(0.5)
        l51.place(x=800,y=250)
        l52.place(x=800,y=410)
        root.update()
        time.sleep(0.5)
        l50.place(x=670,y=630)
        b1.config(state=ACTIVE)     
        root.update()
    elif(c==42):
        l47.destroy()
        l49.place_forget()
        l50.destroy()
        l51.destroy()
        l52.destroy()
        label11.place_forget()
        label12.place_forget()
        c=c+1
    elif(c==43):
        l53.place(x=25, y=150)
        c=c+1
    elif(c==44):
        l53.destroy()
        c=c+1
        l54.grid(row=0, column=0)
        while(c==45):
            time.sleep(0.1)
            l54.config(fg="black")
            root.update()
            time.sleep(0.1)
            l54.config(fg="red")
            time.sleep(0.1)
            root.update()
        
    elif(c==45):
        l54.destroy()
        c=c+1
        l55.place(x=250,y=150)
        e.grid(row=0, column=0)
    elif(c==46):
        n = int(e.get())
        alicebits(n)
        alicebases(n)
        #l57.config(text=alice_bits)
        #l58.config(text=alice_bases)
        c=c+1
    elif(c==47):
        e.destroy()
        l55.destroy()
        print(alice_bases)
        print(alice_bits)
        c=c+1
    elif(c==48):
        c=c+1
        lextra.place(x=500,y=100)
        l59.place(x=0,y=200)
        #l57.place(x=0,y=300)
        l60.place(x=0,y=400)
        #l58.place(x=0,y=500)
        abi=[]
        aba=[]
        b1.config(state=DISABLED)
        for i in range(n):
            abi.append(alice_bits[i])
            l57.config(text=abi)
            l57.place(x=0,y=300)
            aba.append(alice_bases[i])
            l58.config(text=aba)
            l58.place(x=0,y=500)
            time.sleep(0.1)
            root.update()
        b1.config(state=ACTIVE)
        alicequbits(n)
        bobbases(n)
        print(bob_bases)
        #l62.config(text=bob_bases)
        
    elif(c==49):

        l57.destroy()
        l58.destroy()
        l59.destroy()
        l60.destroy()
        bba=[]
        l61.place(x=0,y=200)
        b1.config(state=DISABLED)
        for i in range(n):
            bba.append(bob_bases[i])
            l62.config(text=bba)
            l62.place(x=0,y=300)
            time.sleep(0.1)
            root.update()        
        
        #l62.place(x=0,y=300)
        b1.config(state=ACTIVE)
        c=c+1
    elif(c==50):
        l61.destroy()
        l62.destroy()
        lextra.destroy()
        c=c+1
    elif(c==51):
        c=c+1
        l63.place(x=0,y=200)
    elif(c==52):
        bobqubits(n)
        l63.destroy()
        c=c+1
    elif(c==53):
        l64.place(x=250,y=100)
        apl.place(x=0,y=200)
        bpl.place(x=1000,y=200)
        c=c+1
        l65.config(text=alice_bases)
        l66.config(text=bob_bases)
        l65.place(x=-1200,y=300)
        l66.place(x=1350,y=500)
        root.update_idletasks()
    elif(c==54):
        while(l65.winfo_x()<1310):
            b1.config(state=DISABLED)
            l65.place(x=l65.winfo_x()+5,y=l65.winfo_y())
            l66.place(x=l66.winfo_x()-5,y=l66.winfo_y())
            root.update()
            time.sleep(0.01)
        b1.config(state=ACTIVE)
        c=c+1
    elif(c==55):
        apl.place_forget()
        bpl.place_forget()
        l64.destroy()
        l65.destroy()
        l66.destroy()
        common()
        l67.config(text=commonbases)
        c=c+1
    elif(c==56):
        l68.place(x=0,y=300)
        l67.place(x=200,y=400)
        c=c+1 
    elif(c==57):
        c=c+1
        l68.destroy()
        l67.destroy()
        alicekey()
        bobbits()
        keybobm()
        l70.config(text=key)
        l71.config(text=keybob)
        root.update()
    elif(c==58):
        l69.place(x=0,y=100)
        l72.place(x=0,y=200)
        l70.place(x=0,y=300)
        l73.place(x=0,y=400)
        l71.place(x=0,y=500)
        c=c+1
    elif(c==59):
        l69.destroy()
        l70.destroy()
        l71.destroy()
        l72.destroy()
        l73.destroy()
        c=c+1
        enkeyf()
        dekeyf()
    elif(c==60):
        c=c+1
        l74.place(x=0,y=100)
        l75.place(x=700,y=150)
    elif(c==61):
        c=c+1
        l74.destroy()
        l75.destroy()
        l76.place(x=0,y=200)
        e1.grid(row=0,column=0)
    elif(c==62):
        word = str(e1.get())
        l77.config(text=wordbin(word))       
        l77.place(x=100,y=500)
        l78.place(x=100,y=600)
        l79.config(text=enkey)
        data = encrypt(enkey,wordbin(word)) 
        l80.config(text=data)
        root.update()
        c=c+1
    elif(c==63):
        l78.destroy()
        l77.place_forget()
        l76.destroy()
        e1.destroy()
        l79.place(x=300,y=105)
        l77.place(x=300,y=205)
        l80.place(x=300,y=305)
        root.update()
        l81.place(x=0,y=100)
        l82.place(x=0,y=200)
        l83.place(x=0,y=300)
        l84.place(x=700,y=100)
        l85.place(x=150,y=500)
        c=c+1
    elif(c==64):
        l77.destroy()
        l79.destroy()
        l80.place_forget()
        l81.destroy()
        l82.destroy()
        l83.destroy()
        l84.destroy()
        l85.destroy()
        c=c+1
    elif(c==65):
        c=c+1
        label11.place(x=0,y=200)
        label12.place(x=1000,y=200)
        l86.place(x=0,y=200)
        l80.place(x=0,y=300)
        root.update()
        l49.place(x=980,y=200) 
        while(l80.winfo_x()<1305):
            b1.config(state=DISABLED)
            l80.place(x=l80.winfo_x()+5,y=l80.winfo_y())
            root.update()
            time.sleep(0.01)
        l80.place(x=940,y=600)
        b1.config(state=ACTIVE)        
    elif(c==66):
        l87.config(text=data)
        l88.config(text=dekey)
        datar= decrypt(dekey,data)
        l93.config(text=datar)
        print(datar)
        root.update()
        label11.place_forget()
        label12.place_forget()
        root.update()
        l49.destroy()
        l86.destroy()
        l80.destroy()
        root.update()
        c=c+1
    elif(c==67):
        l89.place(x=0,y=100)
        l91.place(x=0,y=200)
        l90.place(x=0,y=300)
        l88.place(x=300,y=105)
        l87.place(x=300,y=205)
        l93.place(x=300,y=305)
        l92.place(x=700,y=100)
        l95.config(text=binword(datar))
        c=c+1
    elif(c==68):
        l94.place(x=300,y=500)
        l95.place(x=800,y=500)
        c=c+1
    elif(c==69):
        l89.destroy()
        l91.destroy()
        l90.destroy()
        l88.destroy()
        l87.destroy()
        l93.destroy()
        l92.destroy()
        l95.destroy()
        l94.destroy()
        c=c+1
    elif(c==70):
        ty.place(x=475,y=300)
        aman.place(x=800,y=400)
        c=c+1
    elif(c==71):
        root.destroy()        

"""Simulation Part"""
from qutip import *
import numpy as np
from math import *
import random as r


zero = Qobj([[0],[1]])
one = Qobj([[1],[0]])
zer0 = np.array([[0,1]])
zerobra = Qobj(zer0)
on3 = np.array([[1,0]])
onebra = Qobj(on3)
Mplus = zero*zerobra-one*onebra

zerox = (zero+one)/sqrt(2)
onex = (zero-one)/sqrt(2)
zeroxbra = (zerobra+onebra)/sqrt(2)
onexbra = (zerobra-onebra)/sqrt(2)
Mdiag = onex*onexbra-zerox*zeroxbra
alice_bits= []
bob_bases=[]
bob_qubits=[]
alice_bases = []
key=[]
data =[]
enkey = []
pos = []
dekey = []
datar=[]
keybob=[]
word = StringVar
alice_qubits= []
commonbases=[]
bob_bits = []
def alicebits(n):
    global alice_bits
    for i in range(n):
        bits = r.randint(0,1)
        alice_bits.append(bits)
    return alice_bits
 
def alicebases(n):
    global alice_bases
    for i in range(n):
        bases = r.randint(0,1)
        if bases == 0:
            alice_bases.append("+")
        else:
            alice_bases.append("x")
    return alice_bases

def alicequbits(n):
    global alice_qubits
    for i in range(n):
        if alice_bases[i]=='+':
            if alice_bits[i] == 0:
                alice_qubits.append(zero)
            elif alice_bits[i] == 1:
                alice_qubits.append(one)
        elif alice_bases[i]=='x':
            if alice_bits[i] == 0:
                alice_qubits.append(zerox)
            else:
                alice_qubits.append(onex)

def bobbases(n):
    global bob_bases
    for i in range(n):
        bbases = r.randint(0,1)
        if bbases == 0:
            bob_bases.append("+")
        else:
            bob_bases.append("x")

def Measureplus(ket):
  if Mplus*ket == zero:
    return zero
  elif Mplus*ket == (-1)*one:
    return one
  else:
    p = ((ket.dag())*zero)**2
    pr = p.real
    m = r.random()
    if m<=pr:
      return zero
    else:
      return one

def Measurediag(ket):
  if Mdiag*ket == (-1)*zerox:
    return zerox
  elif Mdiag*ket == onex:
    return onex
  else:
    p = ((ket.dag())*zerox)**2
    pr = p.real
    m = r.random()
    if m<=pr:
      return zerox
    else:
      return onex

def bobqubits(n):
    global bob_qubits
    for i in range(n):
        if bob_bases[i]=='+':
            bob_qubits.append(Measureplus(alice_qubits[i]))
        elif bob_bases[i]=='x':
            bob_qubits.append(Measurediag(alice_qubits[i]))
def common():
    global commonbases
    for i in range(n):
        if alice_bases[i] == bob_bases[i]:
            commonbases.append(i)
def alicekey():
    global key
    for i in commonbases:
      key.append(alice_bits[i])

def bobbits():
    global bob_bits
    for i in range(n):
        if bob_bases[i] == '+':
            if bob_qubits[i] == zero:
                bob_bits.append(0)
            elif bob_qubits[i] == one:
                bob_bits.append(1)
        elif bob_bases[i] == 'x':
            if bob_qubits[i] == zerox:
                bob_bits.append(0)
            elif bob_qubits[i] == onex:
                bob_bits.append(1)
    
def keybobm():
    global keybob
    for i in commonbases:
        keybob.append(bob_bits[i])
    
def enkeyf():
    global enkey
    for i in range(0,20):
        p = r.randint(0,len(key)-1)
        enkey.append(key[p])
        pos.append(p)

def dekeyf():
    global dekey
    for i in pos:
        dekey.append(keybob[i])
   

def wordbin(word):
    wdata = []
    for i in range(len(word)):
        if word[i] == 'a':
            wdata.extend([0, 0, 0, 0, 0])
        elif word[i] == 'b':
            wdata.extend([0, 0, 0, 0, 1])
        elif word[i] == 'c':
            wdata.extend([0, 0, 0, 1, 0])
        elif word[i] == 'd':
            wdata.extend([0, 0, 0, 1, 1])
        elif word[i] == 'e':
            wdata.extend([0, 0, 1, 0, 0])
        elif word[i] == 'f':
            wdata.extend([0, 0, 1, 0, 1])
        elif word[i] == 'g':
            wdata.extend([0, 0, 1, 1, 0])
        elif word[i] == 'h':
            wdata.extend([0, 0, 1, 1, 1])
        elif word[i] == 'i':
            wdata.extend([0, 1, 0, 0, 0])
        elif word[i] == 'j':
            wdata.extend([0, 1, 0, 0, 1])
        elif word[i] == 'k':
            wdata.extend([0, 1, 0, 1, 0])
        elif word[i] == 'l':
            wdata.extend([0, 1, 0, 1, 1])
        elif word[i] == 'm':
            wdata.extend([0, 1, 1, 0, 0])
        elif word[i] == 'n':
            wdata.extend([0, 1, 1, 0, 1])
        elif word[i] == 'o':
            wdata.extend([0, 1, 1, 1, 0])
        elif word[i] == 'p':
            wdata.extend([0, 1, 1, 1, 1])
        elif word[i] == 'q':
            wdata.extend([1, 0, 0, 0, 0])
        elif word[i] == 'r':
            wdata.extend([1, 0, 0, 0, 1])
        elif word[i] == 's':
            wdata.extend([1, 0, 0, 1, 0])
        elif word[i] == 't':
            wdata.extend([1, 0, 0, 1, 1])
        elif word[i] == 'u':
            wdata.extend([1, 0, 1, 0, 0])
        elif word[i] == 'v':
            wdata.extend([1, 0, 1, 0, 1])
        elif word[i] == 'w':
            wdata.extend([1, 0, 1, 1, 0])
        elif word[i] == 'x':
            wdata.extend([1, 0, 1, 1, 1])
        elif word[i] == 'y':
            wdata.extend([1, 1, 0, 0, 0])
        elif word[i] == 'z':
            wdata.extend([1, 1, 0, 0, 1])
    return wdata

def encrypt(enkey,word):
  global data
  for i in range(20):
    if enkey[i] == 0:
      data.append(word[i])
    elif enkey[i] ==1:
      if word[i]==0:
        data.append(1)
      elif word[i] ==1:
        data.append(0)
  return data

def decrypt(dekey,word):
  r = []
  for i in range(20):
    if dekey[i] == 0:
      r.append(word[i])
    elif dekey[i] ==1:
      if word[i]==0:
        r.append(1)
      elif word[i] ==1:
        r.append(0)
  return r

def binword(data):
    word = []
    for i in range(0, len(data), 5):
        ff = [data[i], data[i+1], data[i+2], data[i+3], data[i+4]]

        if ff == [0,0,0,0,0]:
            word.append('a')
        elif ff == [0,0,0,0,1]:
            word.append('b')
        elif ff == [0,0,0,1,0]:
            word.append('c')
        elif ff == [0,0,0,1,1]:
            word.append('d')
        elif ff == [0,0,1,0,0]:
            word.append('e')
        elif ff == [0,0,1,0,1]:
            word.append('f')
        elif ff == [0,0,1,1,0]:
            word.append('g')
        elif ff == [0,0,1,1,1]:
            word.append('h')
        elif ff == [0,1,0,0,0]:
            word.append('i')
        elif ff == [0,1,0,0,1]:
            word.append('j')
        elif ff == [0,1,0,1,0]:
            word.append('k')
        elif ff == [0,1,0,1,1]:
            word.append('l')
        elif ff == [0,1,1,0,0]:
            word.append('m')
        elif ff == [0,1,1,0,1]:
            word.append('n')
        elif ff == [0,1,1,1,0]:
            word.append('o')
        elif ff == [0,1,1,1,1]:
            word.append('p')
        elif ff == [1,0,0,0,0]:
            word.append('q')
        elif ff == [1,0,0,0,1]:
            word.append('r')
        elif ff == [1,0,0,1,0]:
            word.append('s')
        elif ff == [1,0,0,1,1]:
            word.append('t')
        elif ff == [1,0,1,0,0]:
            word.append('u')
        elif ff == [1,0,1,0,1]:
            word.append('v')
        elif ff == [1,0,1,1,0]:
            word.append('w')
        elif ff == [1,0,1,1,1]:
            word.append('x')
        elif ff == [1,1,0,0,0]:
            word.append('y')
        elif ff == [1,1,0,0,1]:
            word.append('z')
        else:
            word.append('?')  # optional: unknown sequence

    return ''.join(word)

     
root = Tk()
root.title("BB84 Simulation") 
icon = PhotoImage(file='dp.png')
root.iconphoto(True,icon)
root.update()
root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=1)
root.configure(bg='black')
root.geometry("500x500")  # Set window size
label1 = Label(root, text="BB84 Protocol", font=("Arial", 50),fg="white",bg="black")
label1.grid(row=0, column=0)# Center both vertically and horizontally  
pi = PhotoImage(file="culture2.png")
label3=Label(image=pi,bg="red")
ajk=PhotoImage(file="C:\\Users\\AMAN TALLUR\\OneDrive\\Desktop\\Jupyter test\\label.png")
label2=Label(root,image=ajk,bg="red")
label4=Label(root,
               text="Alice chooses 2 basis, the + basis and the x basis. She also chooses either to send the zero qubit or the one", 
               font=("Arial", 19),fg="black",bg="black")
label5=Label(root,
               text="qubit in that basis. Bob also chooses whether to measure the oncoming qubit in + or x basis-:", 
               font=("Arial", 19),fg="black",bg="black")
label6=Label(root,
               text="Bits       Bases       Polarization Angle", 
               font=("Arial", 20),fg="black",bg="black")
label7=Label(root,
               text="0              +                   0°", 
               font=("Arial", 20),fg="black",bg="black")
label8=Label(root,
               text="1              +                  90°", 
               font=("Arial", 20),fg="black",bg="black")
label9=Label(root,
               text="0              x                 -45°", 
               font=("Arial", 20),fg="black",bg="black")
label10=Label(root,
               text="1              x                  45°", 
               font=("Arial", 20),fg="black",bg="black")
alicepi=PhotoImage(file="Alice.png")
label11=Label(root,image=alicepi,bg="black")
bobpi=PhotoImage(file="Bob.png")
label12=Label(root,image=bobpi,bg="black")

label13=Label(root,text="Case 1:- Alice sends 0 in the + basis and Bob measures in + basis",font=("Arial", 20),fg="black",bg="black")
zinplus=PhotoImage(file="0inplus.png")
label14=Label(root,image=zinplus,bg="black")
label15=Label(root,text="Measurement in + Basis",font=("Arial", 20),fg="red",bg="black")
label16=Label(root,text="Bob measures the bit as 0",font=("Arial", 20),fg="red",bg="black")

label17=Label(root,text="Case 2:- Alice sends 1 in the + basis and Bob measures in + basis",font=("Arial", 20),fg="black",bg="black")
oinplus=PhotoImage(file="1inplus.png")
label18=Label(root,image=oinplus,bg="black")
label19=Label(root,text="Measurement in + Basis",font=("Arial", 20),fg="red",bg="black")
label20=Label(root,text="Bob measures the bit as 1",font=("Arial", 20),fg="red",bg="black")

label21=Label(root,text="Case 3:- Alice sends 0 in the x basis and Bob measures in x basis",font=("Arial", 20),fg="black",bg="black")
zindiag=PhotoImage(file="0indiag.png")
label22=Label(root,image=zindiag,bg="black")
label23=Label(root,text="Measurement in x Basis",font=("Arial", 20),fg="red",bg="black")
label24=Label(root,text="Bob measures the bit as 0",font=("Arial", 20),fg="red",bg="black")

label25=Label(root,text="Case 4:- Alice sends 1 in the x basis and Bob measures in x basis",font=("Arial", 20),fg="black",bg="black")
oindiag=PhotoImage(file="1indiag.png")
label26=Label(root,image=oindiag,bg="black")
label27=Label(root,text="Measurement in x Basis",font=("Arial", 20),fg="red",bg="black")
label28=Label(root,text="Bob measures the bit as 1",font=("Arial", 20),fg="red",bg="black")

label29=Label(root,text="Bases Mismatch Case 1:- Alice sends 1 in the + basis and Bob measures in x basis",font=("Arial", 20),fg="red",bg="black")
label30=Label(root,image=oinplus,bg="black")
label31=Label(root,text="Measurement in x Basis",font=("Arial", 20),fg="red",bg="black")
label32=Label(root,text="Bob measures the bit as either 1 or 0",font=("Arial", 20),fg="red",bg="black")
label33=Label(root,image=zindiag,bg="black")
label34=Label(root,image=oindiag,bg="black")

label35=Label(root,text="Bases Mismatch Case 2:- Alice sends 0 in the + basis and Bob measures in x basis",font=("Arial", 20),fg="red",bg="black")
label36=Label(root,image=zinplus,bg="black")
label37=Label(root,text="Measurement in x Basis",font=("Arial", 20),fg="red",bg="black")
label38=Label(root,text="Bob measures the bit as either 1 or 0",font=("Arial", 20),fg="red",bg="black")
label39=Label(root,image=zindiag,bg="black")
label40=Label(root,image=oindiag,bg="black")

l41=Label(root,text="Bases Mismatch Case 3:- Alice sends 0 in the x basis and Bob measures in + basis",font=("Arial", 20),fg="red",bg="black")
l42=Label(root,image=zindiag,bg="black")
l43=Label(root,text="Measurement in + Basis",font=("Arial", 20),fg="red",bg="black")
l44=Label(root,text="Bob measures the bit as either 1 or 0",font=("Arial", 20),fg="red",bg="black")
l45=Label(root,image=zinplus,bg="black")
l46=Label(root,image=oinplus,bg="black")

l47=Label(root,text="Bases Mismatch Case 4:- Alice sends 1 in the x basis and Bob measures in + basis",font=("Arial", 20),fg="red",bg="black")
l48=Label(root,image=oindiag,bg="black")
l49=Label(root,text="Measurement in + Basis",font=("Arial", 20),fg="red",bg="black")
l50=Label(root,text="Bob measures the bit as either 1 or 0",font=("Arial", 20),fg="red",bg="black")
l51=Label(root,image=zinplus,bg="black")
l52=Label(root,image=oinplus,bg="black")

t=PhotoImage(file="text.png")
l53=Label(root,image=t,bg="yellow")
l54=Label(root,text="Click Next to start the Simulation",font=("Arial", 30),fg="red",bg="black")
l55=Label(root,text="Enter the number of bits you want Alice to send to Bob(100 recomended)",font=("Arial", 20),fg="red",bg="black")
l56=Label(root,text="Alice randomly chooses her bits and bases",font=("Arial", 20),fg="red",bg="black")
b1=Button(root,text="Next",command=next,font=("Comic Sans",15),activebackground="black",activeforeground="white")
b1.place(relx=0.5, rely=1.0,anchor='sw')
e=Entry(root,font=("Arial", 20),fg="red",bg="black")
l59=Label(root,text="Alice sends these bits-:",font=("Comic Sans",20),fg="red",bg="black")
lextra = Label(root,text="Using a randomizer-:",font=("Comic Sans",20),fg="red",bg="black")
l57 = Label(root,text=alice_bits,font=("Comic Sans",10),fg="red",bg="black")
l60=Label(root,text="in these bases-:",font=("Comic Sans",20),fg="red",bg="black")
l58 = Label(root,text=alice_bases,font=("Comic Sans",10),fg="red",bg="black")
l61=Label(root,text="Now Bob measures in these bases-:",font=("Comic Sans",20),fg="red",bg="black")
l62 = Label(root,text=bob_bases,font=("Comic Sans",10),fg="red",bg="black")
l63=Label(root,text="Now Bob measures the Bits he recieves in his chosen bases.",font=("Comic Sans",20),fg="red",bg="black")
l64=Label(root,text="Now Alice and Bob converse traditionally to find out common bases",font=("Comic Sans",20),fg="red",bg="black")
l65 = Label(root,text=alice_bases,font=("Comic Sans",10),fg="red",bg="black")
l66 = Label(root,text=bob_bases,font=("Comic Sans",10),fg="red",bg="black")
l67 = Label(root,font=("Comic Sans",10),fg="red",bg="black")
l68 = Label(root,text="The indices where same bases were used are-:",font=("Comic Sans",20),fg="red",bg="black")
l69 = Label(root,text="Alice and Bob now make their raw key using the indices",font=("Comic Sans",20),fg="red",bg="black")
l70 = Label(root,font=("Comic Sans",15),fg="red",bg="black")
l71 = Label(root,font=("Comic Sans",15),fg="red",bg="black")
l72 = Label(root,text="Alice's Raw key",font=("Comic Sans",20),fg="red",bg="black")
l73 = Label(root,text="Bob's Raw key",font=("Comic Sans",20),fg="red",bg="black")
l74 = Label(root,text="Now Alice encrypts a word and sends it to Bob using this dictionary",font=("Comic Sans",20),fg="red",bg="black")
dic = PhotoImage(file="dict.png")
l75 = Label(root,image=dic)
l76 = Label(root,text = "Enter the 4 Letter word to be sent by Alice",font=("Comic Sans",20),fg="red",bg="black")
e1=Entry(root,font=("Arial", 20),fg="red",bg="black")
l77 = Label(root,font=("Comic Sans",15),fg="red",bg="black")
l78 = Label(root,text = "This is the word in bit form",font=("Comic Sans",20),fg="red",bg="black")
l79 = Label(root,font=("Comic Sans",15),fg="red",bg="black")
l80 = Label(root,font=("Comic Sans",15),fg="red",bg="black")
l81 = Label(root,text = "Alice's Key-:(Enkey)",font=("Comic Sans",20),fg="red",bg="black")
l82 = Label(root,text = "Word in binary-:",font=("Comic Sans",20),fg="red",bg="black")
l83 = Label(root,text = "Encrypted Data",font=("Comic Sans",20),fg="red",bg="black")
rules = PhotoImage(file="rules.png")
l84 = Label(root,image=rules,bg="black")
l85 = Label(root,text = "Now Alice and Bob set their bases to +.\n Alice sends the data bit by bit and Bob measures",font=("Comic Sans",20),fg="red",bg="black")
l86 = Label(root,text = "Sends in + basis",font=("Comic Sans",20),fg="red",bg="black")
ap = PhotoImage(file="Alicep.png")
bp = PhotoImage(file="Bobp.png")
apl = Label(root,image=ap,bg="black")
bpl = Label(root,image=bp,bg="black")
l87 = Label(root,font=("Comic Sans",15),fg="red",bg="black")
l88 = Label(root,font=("Comic Sans",15),fg="red",bg="black")
l89 = Label(root,text = "Bob's Key-:(Dekey)",font=("Comic Sans",20),fg="red",bg="black")
l90 = Label(root,text = "Decrypted word",font=("Comic Sans",20),fg="red",bg="black")
l91 = Label(root,text ="Recieved Data",font=("Comic Sans",20),fg="red",bg="black")
rulesd = PhotoImage(file="rulesd.png")
l92 = Label(root,image=rulesd,bg="black")
l93 = Label(root,font=("Comic Sans",15),fg="red",bg="black")
l94 = Label(root,text ="Bob decrypts the word to be-:",font=("Comic Sans",20),fg="red",bg="black")
l95 = Label(root,font=("Comic Sans",20),fg="red",bg="black")
ty = Label(root,text="Thank You",font=("Comic Sans",50),fg="red",bg="black")
aman = Label(root,text="-Aman Tallur",font=("Comic Sans",20),fg="red",bg="black")

root.mainloop()