 # -*- coding: utf-8 -*-
"""
Created on Tue Jul 15 11:30:20 2025

@author: AMAN TALLUR
"""
c=1
def next():
    global c
    global n
    global sa
    global sb
    global errorv
    global alice_bits
    global bob_bases
    global bob_qubits
    global alice_bases 
    global eve_bits
    global key
    global data 
    global enkey 
    global pos 
    global dekey 
    global datar
    global keybob
    global word 
    global alice_qubits
    global commonbases
    global bob_bits 
    global eve_bases
    global eve_qubits
    if(c==1):
        while(label1.winfo_y()>0):
            b1.config(state=DISABLED)
            label1.place(x=label1.winfo_x(),y=label1.winfo_y()-1)
            root.update()
            time.sleep(0.001)
        b1.config(state=ACTIVE)
        c=c+1
    elif(c==2):
        l2.grid(row=0, column=0)
        c=c+1
    elif(c==3):
        c=c+1
        l2.destroy()
    elif(c==4):
        c=c+1
        alicel.place(x=0,y=150)
        evel.place(x=500,y=150)
        bobl.place(x=1000,y=150)
        l3.place(x=250,y=90)
    elif(c==5):
        l3.destroy()
        l4.place(x=150,y=70)
        root.update()
        c=c+1
    elif(c==6):
        l4.destroy()
        l5.place(x=50,y=90)
        plus.place(x=635,y=130)
        plus2.place(x=1135,y=130)
        zerol.place(x=0,y=480)
        root.update()
        c=c+1
    elif(c==7):
        b1.config(state=DISABLED)
        root.update()
        while(zerol.winfo_x()<500):
            zerol.place(x=zerol.winfo_x()+5,y=zerol.winfo_y())
            root.update()
            time.sleep(0.01)
        zerol.place_forget()
        root.update()
        time.sleep(1)
        zerol.place(x=540,y=480)
        b1.config(state=ACTIVE)
        c=c+1
    elif(c==8):
        l6.place(x=410,y=470)
        c=c+1
    elif(c==9):
        l6.destroy()
        c=c+1
    elif(c==10):
        b1.config(state=DISABLED)
        root.update()
        while(zerol.winfo_x()<1000):
            zerol.place(x=zerol.winfo_x()+5,y=zerol.winfo_y())
            root.update()
            time.sleep(0.01)
        zerol.place_forget()
        root.update()
        time.sleep(1)
        zerol.place(x=1040,y=480)
        c=c+1
        b1.config(state=ACTIVE)
    elif(c==11):
        l7.place(x=810,y=470)
        c=c+1
    elif(c==12):
        l7.destroy()
        zerol.place_forget()
        l5.destroy()
        c=c+1
    elif(c==13):
        l8.place(x=50,y=90)
        onel.place(x=0,y=480)
        root.update()
        c=c+1
    elif(c==14):
        b1.config(state=DISABLED)
        while(onel.winfo_x()<500):
            onel.place(x=onel.winfo_x()+5,y=onel.winfo_y())
            root.update()
            time.sleep(0.01)
        onel.place_forget()
        root.update()
        time.sleep(1)
        onel.place(x=565,y=480)
        c=c+1
        b1.config(state=ACTIVE)
    elif(c==15):
        l9.place(x=410,y=470)
        c=c+1
    elif(c==16):
        l9.destroy()
        c=c+1
    elif(c==17):
        b1.config(state=DISABLED)
        root.update()
        while(onel.winfo_x()<1000):
            onel.place(x=onel.winfo_x()+5,y=onel.winfo_y())
            root.update()
            time.sleep(0.01)
        onel.place_forget()
        root.update()
        time.sleep(1)
        onel.place(x=1070,y=480)
        c=c+1
        b1.config(state=ACTIVE)
    elif(c==18):
        l10.place(x=810,y=470)
        c=c+1
    elif(c==19):
        l10.destroy()
        onel.place_forget()
        plus.place_forget()
        plus2.place_forget()
        l8.destroy()
        root.update()
        c=c+1
    elif(c==20):
        diag.place(x=635,y=130)
        diag2.place(x=1135,y=130)
        l11.place(x=50,y=90)
        onexl.place(x=0,y=500)
        root.update()
        c=c+1
    elif(c==21):
        b1.config(state=DISABLED)
        while(onexl.winfo_x()<500):
            onexl.place(x=onexl.winfo_x()+5,y=onexl.winfo_y())
            root.update()
            time.sleep(0.01)
        onexl.place_forget()
        root.update()
        time.sleep(1)
        onexl.place(x=565,y=500)
        c=c+1
        b1.config(state=ACTIVE)
    elif(c==22):
        l12.place(x=410,y=470)
        c=c+1
    elif(c==23):
        b1.config(state=DISABLED) 
        l12.destroy()
        while(onexl.winfo_x()<1000):
            onexl.place(x=onexl.winfo_x()+5,y=onexl.winfo_y())
            root.update()
            time.sleep(0.01)
        onexl.place_forget()
        root.update()
        time.sleep(1)
        onexl.place(x=1070,y=500)
        c=c+1
        b1.config(state=ACTIVE)       
    elif(c==24):
        l13.place(x=810,y=470)
        root.update()
        c=c+1
    elif(c==25):
        l13.destroy()
        l11.destroy()
        onexl.place_forget()
        c=c+1
    elif(c==26):
        l14.place(x=50,y=90)
        zeroxl.place(x=0,y=500)
        root.update()
        c=c+1
    elif(c==27):
        b1.config(state=DISABLED)
        while(zeroxl.winfo_x()<500):
            zeroxl.place(x=zeroxl.winfo_x()+5,y=zeroxl.winfo_y())
            root.update()
            time.sleep(0.01)
        zeroxl.place_forget()
        root.update()
        time.sleep(1)
        zeroxl.place(x=565,y=500)
        c=c+1
        b1.config(state=ACTIVE)
    elif(c==28):
        l15.place(x=410,y=470)
        c=c+1
    elif(c==29):
        l15.destroy()
        b1.config(state=DISABLED) 
        while(zeroxl.winfo_x()<1000):
            zeroxl.place(x=zeroxl.winfo_x()+5,y=zeroxl.winfo_y())
            root.update()
            time.sleep(0.01)
        zeroxl.place_forget()
        root.update()
        time.sleep(1)
        zeroxl.place(x=1070,y=500)
        c=c+1
        b1.config(state=ACTIVE)       
    elif(c==30):
        l16.place(x=810,y=470)
        root.update()
        c=c+1
    elif(c==31):
        l16.destroy()
        l14.destroy()
        diag.place_forget()
        diag2.place_forget()
        zeroxl.place_forget()
        c=c+1
    elif(c==32):
        l17.place(x=50,y=90)
        diag.place(x=635,y=130)
        plus2.place(x=1135,y=130)
        zerol.place(x=0,y=500)
        root.update()
        c=c+1
    elif(c==33):
        b1.config(state=DISABLED)
        while(zerol.winfo_x()<500):
            zerol.place(x=zerol.winfo_x()+5,y=zerol.winfo_y())
            root.update()
            time.sleep(0.01)
        zerol.place_forget()
        root.update()
        time.sleep(1)
        ozdiagl.place(x=565,y=500)
        c=c+1
        b1.config(state=ACTIVE)
    elif(c==34):
        l18.place(x=400,y=470)
        c=c+1
    elif(c==35):
        l18.place_forget()
        b1.config(state=DISABLED) 
        while(ozdiagl.winfo_x()<1000):
            ozdiagl.place(x=ozdiagl.winfo_x()+5,y=ozdiagl.winfo_y())
            root.update()
            time.sleep(0.01)
        ozdiagl.place_forget()
        root.update()
        time.sleep(1)
        ozplusl.place(x=1070,y=500)
        c=c+1
        b1.config(state=ACTIVE)       
    elif(c==36):
        l19.place(x=830,y=460)
        root.update()
        c=c+1
    elif(c==37):
        l17.destroy()
        l19.place_forget()
        ozplusl.place_forget()
        c=c+1
    elif(c==38):
        l20.place(x=50,y=90)
        onel.place(x=0,y=500)
        root.update()
        c=c+1
    elif(c==39):
        b1.config(state=DISABLED)
        while(onel.winfo_x()<500):
            onel.place(x=onel.winfo_x()+5,y=onel.winfo_y())
            root.update()
            time.sleep(0.01)
        onel.place_forget()
        root.update()
        time.sleep(1)
        ozdiagl.place(x=565,y=500)
        c=c+1
        b1.config(state=ACTIVE)
    elif(c==40):
        l18.place(x=400,y=470)
        c=c+1
    elif(c==41):
        l18.destroy()
        b1.config(state=DISABLED) 
        while(ozdiagl.winfo_x()<1000):
            ozdiagl.place(x=ozdiagl.winfo_x()+5,y=ozdiagl.winfo_y())
            root.update()
            time.sleep(0.01)
        ozdiagl.place_forget()
        root.update()
        time.sleep(1)
        ozplusl.place(x=1070,y=500)
        c=c+1
        b1.config(state=ACTIVE)       
    elif(c==42):
        l19.place(x=830,y=460)
        root.update()
        c=c+1
    elif(c==43):
        l20.destroy()
        l19.destroy()
        diag.place_forget()
        plus2.place_forget()
        ozplusl.place_forget()
        c=c+1
    elif(c==44):
        plus.place(x=635,y=130)
        diag2.place(x=1135,y=130)
        l21.place(x=50,y=90)
        zeroxl.place(x=0,y=500)
        root.update()
        c=c+1
    elif(c==45):
        b1.config(state=DISABLED)
        while(zeroxl.winfo_x()<500):
            zeroxl.place(x=zeroxl.winfo_x()+5,y=zeroxl.winfo_y())
            root.update()
            time.sleep(0.01)
        zeroxl.place_forget()
        root.update()
        time.sleep(1)
        ozplusl.place(x=565,y=500)
        c=c+1
        b1.config(state=ACTIVE)
    elif(c==46):
        l23.place(x=400,y=470)
        c=c+1
    elif(c==47):
        l23.place_forget()
        b1.config(state=DISABLED) 
        while(ozplusl.winfo_x()<1000):
            ozplusl.place(x=ozplusl.winfo_x()+5,y=ozplusl.winfo_y())
            root.update()
            time.sleep(0.01)
        ozplusl.place_forget()
        root.update()
        time.sleep(1)
        ozdiagl.place(x=1070,y=500)
        c=c+1
        b1.config(state=ACTIVE)       
    elif(c==48):
        l24.place(x=830,y=460)
        root.update()
        c=c+1        
    elif(c==49):
        l21.destroy()
        l24.place_forget()
        ozdiagl.place_forget()
        c=c+1
    elif(c==50):
        l22.place(x=50,y=90)
        onexl.place(x=0,y=500)
        root.update()
        c=c+1
    elif(c==51):
        b1.config(state=DISABLED)
        while(onexl.winfo_x()<500):
            onexl.place(x=onexl.winfo_x()+5,y=onexl.winfo_y())
            root.update()
            time.sleep(0.01)
        onexl.place_forget()
        root.update()
        time.sleep(1)
        ozplusl.place(x=565,y=500)
        c=c+1
        b1.config(state=ACTIVE)
    elif(c==52):
        l23.place(x=400,y=470)
        c=c+1
    elif(c==53):
        l23.place_forget()
        b1.config(state=DISABLED) 
        while(ozplusl.winfo_x()<1000):
            ozplusl.place(x=ozplusl.winfo_x()+5,y=ozplusl.winfo_y())
            root.update()
            time.sleep(0.01)
        ozplusl.place_forget()
        root.update()
        time.sleep(1)
        ozdiagl.place(x=1070,y=500)
        c=c+1
        b1.config(state=ACTIVE)       
    elif(c==54):
        l24.place(x=830,y=460)
        root.update()
        c=c+1        
    elif(c==55):
        l22.destroy()
        alicel.place_forget()
        bobl.place_forget()
        evel.place_forget()
        plus.place_forget()
        diag2.place_forget()
        l24.place_forget()
        ozdiagl.place_forget()
        c=c+1
    elif(c==56):
        label1.place_forget()
        aebl.place(x=0,y=0)
        legl.place(x=700,y=0)
        l25.place(x=700,y=300)
        c=c+1
    elif(c==57):
        aebl.place_forget()
        legl.place_forget()
        l25.place_forget()
        c=c+1
    elif(c==58):
        tevel.place(x=75,y=100 )
        c=c+1
    elif(c==59):
        tevel.destroy()
        c=c+1
    elif(c==60):
        c=c+1
        l26.grid(row=0, column=0)
        while(c==61):
            time.sleep(0.1)
            l26.config(fg="black")
            root.update()
            time.sleep(0.1)
            l26.config(fg="red")
            time.sleep(0.1)
            root.update()
    elif(c==61):
        l26.destroy()
        c=c+1
        e.grid(row=0,column=0)
        l27.place(x=200,y=200)
    elif(c==62):
        n = int(e.get())
        c=c+1
        alicebases(n)
        alicebits(n)
        alicequbits(n)

        print(n)
    elif(c==63):
        e.destroy()
        abi = []
        aba = []
        l27.destroy()
        c=c+1
        a = 0
        lextra.place(x=500,y=100)
        l30.place(x=0,y=200)
        b1.config(state=DISABLED)
        for i in range(n):
            abi.append(str(alice_bits[i]))  # Make sure it's string
            l28.config(text=''.join(abi))   # Convert list to string
            l28.place(x=300, y=300)
            time.sleep(0.01)
            root.update()
            a += 1
            if a % 100 == 0:
                abi.append("\n")
                l28.config(text=''.join(abi))
                l28.place(x=300, y=300)
                time.sleep(0.01)
                root.update()
        b1.config(state=ACTIVE)
        a=0
        l29.place(x=0,y=500)
        l31.place(x=0,y=400)
        b1.config(state=DISABLED)
        for i in range(n):
            aba.append(str(alice_bases[i]))  # Make sure it's string
            l29.config(text=''.join(aba))   # Convert list to string
            l29.place(x=300, y=500)
            time.sleep(0.01)
            root.update()
            a += 1
            if a % 100 == 0:
                aba.append("\n")
                l29.config(text=''.join(aba))
                l29.place(x=300, y=500)
                time.sleep(0.01)
                root.update()
        b1.config(state=ACTIVE)
        
    elif(c==64):
        bobbases(n)
        evebases(n)
        l28.destroy()
        l29.destroy()
        l30.destroy()
        l31.destroy()
        c=c+1
        a=0
        bba = []
        eba = []
        l32.place(x=0,y=200)
        b1.config(state=DISABLED)
        for i in range(n):
            bba.append(str(bob_bases[i]))  # Make sure it's string
            l33.config(text=''.join(bba))   # Convert list to string
            l33.place(x=300, y=300)
            time.sleep(0.01)
            root.update()
            a += 1
            if a % 100 == 0:
                bba.append("\n")
                l33.config(text=''.join(bba))
                l33.place(x=300, y=300)
                time.sleep(0.01)
                root.update()
        b1.config(state=ACTIVE)
        a=0
        l34.place(x=0,y=500)
        l35.place(x=0,y=400)
        b1.config(state=DISABLED)
        for i in range(n):
            eba.append(str(eve_bases[i]))  # Make sure it's string
            l34.config(text=''.join(eba))   # Convert list to string
            l34.place(x=300, y=500)
            time.sleep(0.01)
            root.update()
            a += 1
            if a % 100 == 0:
                eba.append("\n")
                l34.config(text=''.join(eba))
                l34.place(x=300, y=500)
                time.sleep(0.01)
                root.update()
        b1.config(state=ACTIVE)
    elif(c==65):
        l32.destroy()
        l33.destroy()
        l34.destroy()
        l35.destroy()
        lextra.destroy()
        c=c+1
        evequbits(n)
        evebits(n)
        l36.place(x=200,y=0)
        l37.config(text=alice_bits)
        print(alice_bits)
        alicel.place(x=0,y=150)
        evel.place(x=1000,y=150)
        l37.place(x=-5505,y=350)
    elif(c==66):
        c=c+1
        b1.config(state=DISABLED)
        while(l37.winfo_x()!=2005):
            l37.place(x=l37.winfo_x()+10,y=l37.winfo_y())
            root.update()
            time.sleep(0.01)
            root.update()
        l37.destroy()
        b1.config(state=ACTIVE)
        root.update()
    elif(c==67):
        alicel.place_forget()
        evel.place_forget()
        l36.destroy()
        c=c+1
        l38.place(x=120,y=0)
        evel.place(x=0,y=150)
        bobl.place(x=1000,y=150)
        bobqubits(n)
        bobbits()
        l39.config(text=eve_bits)
        l39.place(x=-5505,y=350)
    elif(c==68):
        c=c+1
        b1.config(state=DISABLED)
        while(l39.winfo_x()!=2005):
            l39.place(x=l39.winfo_x()+10,y=l39.winfo_y())
            root.update()
            time.sleep(0.01)
            root.update()
        l39.destroy()
        b1.config(state=ACTIVE)
        root.update()     
    elif(c==69):
        c=c+1
        l38.destroy()
        bobl.place_forget()
        bobpl.place(x=1000,y=150)
        evel.place_forget()
        alicepl.place(x=0,y=150)
        l40.place(x=250,y=0)
        l41.config(text=alice_bases)
        l42.config(text=bob_bases)
        l41.place(x=-5805,y=200)
        l42.place(x=1280,y=500)
    elif(c==70):
        common()
        c=c+1
        b1.config(state=DISABLED)
        while(l41.winfo_x()!=2005):
            l41.place(x=l41.winfo_x()+10,y=l41.winfo_y())
            l42.place(x=l42.winfo_x()-10,y=l42.winfo_y())
            root.update()
            time.sleep(0.01)
            root.update()
        b1.config(state=ACTIVE)
        l41.destroy()
        l42.destroy() 
    elif(c==71):
        cb=[]
        a=0
        c=c+1
        alicepl.place_forget()
        bobpl.place_forget()
        l40.destroy()
        l44.place(x=500,y=0)
        b1.config(state=DISABLED)
        for i in range(len(commonbases)):
            cb.append(str(commonbases[i]))  # Make sure it's string
            l43.config(text=''.join(cb))   # Convert list to string
            l43.place(x=0, y=200)
            time.sleep(0.01)
            root.update()
            a += 1
            if a % 50 == 0:
                cb.append("\n")
                l43.config(text=''.join(cb))
                l43.place(x=0, y=200)
                time.sleep(0.01)
                root.update()
            cb.append(",")  # Make sure it's string
            l43.config(text=''.join(cb))
        b1.config(state=ACTIVE)        
    elif(c==72):
        c=c+1
        alicekey()
        keybobm()
        l44.destroy()
        l43.destroy()
        l45.place(x=0,y=200)
        l46.place(x=0,y=400)
        ark=[]
        brk=[]
        a=0
        b1.config(state=DISABLED)
        for i in range(len(key)):
            ark.append(str(key[i]))  # Make sure it's string
            l47.config(text=''.join(ark))   # Convert list to string
            l47.place(x=0, y=250)
            time.sleep(0.01)
            root.update()
            a += 1
            if a % 100 == 0:
                ark.append("\n")
                l47.config(text=''.join(ark))
                l47.place(x=0, y=250)
                time.sleep(0.01)
                root.update()
        b1.config(state=ACTIVE)
        b1.config(state=DISABLED)
        a=0
        for i in range(len(keybob)):
            brk.append(str(keybob[i]))  # Make sure it's string
            l48.config(text=''.join(brk))   # Convert list to string
            l48.place(x=0, y=450)
            time.sleep(0.01)
            root.update()
            a += 1
            if a % 100 == 0:
                brk.append("\n")
                l48.config(text=''.join(brk))
                l48.place(x=0, y=450)
                time.sleep(0.01)
                root.update()
        b1.config(state=ACTIVE)
    elif(c==73):
        l45.destroy()
        l46.destroy()
        l47.destroy()
        error()
        l48.destroy()
        l49.grid(row=0,column=0)
        c=c+1
    elif(c==74):
        l49.destroy()
        l50.config(text=sa)
        l51.config(text=sb)
        l52.place(x=0,y=100)
        l53.place(x=0,y=300)
        l50.place(x=0,y=200)
        l51.place(x=0,y=400)
        c=c+1
    elif(c==75):
        l50.destroy()
        l51.destroy()
        l52.destroy()
        l53.destroy()
        l54.place(x=300,y=0)
        l55.config(text=errorv)
        l55.place(x=300,y=100)
        c=c+1
    elif(c==76):
        l56.config(text="There has been eavesdropping and protocol is abandoned")
        if errorv>=10:
            l56.place(x=200,y=200)
        c=c+1
    elif(c==77):
        c=c+1
        l57.place(x=150,y=300)
    elif(c==78):
        enkeyf()
        dekeyf()
        l54.destroy()
        l55.destroy()
        l56.destroy()
        l57.destroy()
        c=c+1
    elif(c==79):
        c=c+1
        l74.place(x=0,y=100)
        l75.place(x=700,y=150)
    elif(c==80):
        c=c+1
        l74.destroy()
        l75.destroy()
        l76.place(x=0,y=200)
        e1.grid(row=0,column=0)
    elif(c==81):
        word = str(e1.get())
        l77.config(text=wordbin(word))       
        l77.place(x=100,y=500)
        l78.place(x=100,y=600)
        l79.config(text=enkey)
        data = encrypt(enkey,wordbin(word)) 
        l80.config(text=data)
        root.update()
        c=c+1
    elif(c==82):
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
    elif(c==83):
        l77.destroy()
        l79.destroy()
        l80.place_forget()
        l81.destroy()
        l82.destroy()
        l83.destroy()
        l84.destroy()
        l85.destroy()
        c=c+1
    elif(c==84):
        c=c+1
        alicel.place(x=0,y=200)
        bobl.place(x=1000,y=200)
        l86.place(x=0,y=200)
        l80.place(x=0,y=300)
        root.update()
        l58.place(x=980,y=200) 
        while(l80.winfo_x()<1305):
            b1.config(state=DISABLED)
            l80.place(x=l80.winfo_x()+5,y=l80.winfo_y())
            root.update()
            time.sleep(0.01)
        l80.place(x=940,y=600)
        b1.config(state=ACTIVE)        
    elif(c==85):
        l87.config(text=data)
        l88.config(text=dekey)
        datar= decrypt(dekey,data)
        l93.config(text=datar)
        print(datar)
        root.update()
        alicel.place_forget()
        bobl.place_forget()
        root.update()
        l58.destroy()
        l86.destroy()
        l80.destroy()
        root.update()
        c=c+1
    elif(c==86):
        l89.place(x=0,y=100)
        l91.place(x=0,y=200)
        l90.place(x=0,y=300)
        l88.place(x=300,y=105)
        l87.place(x=300,y=205)
        l93.place(x=300,y=305)
        l92.place(x=700,y=100)
        l95.config(text=binword(datar))
        c=c+1
    elif(c==87):
        l94.place(x=300,y=500)
        l95.place(x=800,y=500)
        c=c+1
    elif(c==88):
        l89.destroy()
        l91.destroy()
        l90.destroy()
        l88.destroy()
        l87.destroy()
        l93.destroy()
        l92.destroy()
        l95.destroy()
        l94.destroy()
        l96.grid(row=0,column=0)
        c=c+1
    elif(c==89):
        l96.destroy()
        ty.place(x=475,y=300)
        aman.place(x=800,y=400)
        c=c+1
    elif(c==90):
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
sa = []
sb = []
bob_bases=[]
bob_qubits=[]
errorv=0
eve_bits=[]
alice_bases = []
key=[]
data =[]
enkey = []
pos = []
dekey = []
datar=[]
keybob=[]
word = ""
alice_qubits= []
commonbases=[]
bob_bits = []
eve_bases=[]
eve_qubits=[]
def evebases(n):
    global eve_bases
    for i in range(n):
        ebases = r.randint(0,1)
        if ebases == 0:
            eve_bases.append("+")
        else:
            eve_bases.append("x")
def evequbits(n):
    global eve_qubits
    for i in range(n):
        if eve_bases[i]=='+':
            eve_qubits.append(Measureplus(alice_qubits[i]))
        elif eve_bases[i]=='x':
            eve_qubits.append(Measurediag(alice_qubits[i]))
def evebits(n):
    global eve_bits
    for i in range(n):
        if eve_bases[i]=='+':
            if eve_qubits[i]==zero:
                eve_bits.append(0)
            else:
                eve_bits.append(1)
        elif eve_bases[i]=='x':
            if eve_qubits[i]==zerox:
                eve_bits.append(0)
            else:
                eve_bits.append(1)       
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
            bob_qubits.append(Measureplus(eve_qubits[i]))
        elif bob_bases[i]=='x':
            bob_qubits.append(Measurediag(eve_qubits[i]))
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

def error():
    global sa
    global sb
    global key
    global keybob
    global errorv
    err = 0
    z = int(len(key)/5)
    for i in range(z):
        x = r.randint(0,len(key)-1)
        sa.append(key[x])
        sb.append(keybob[x])
        if key[x] != keybob[x]:
            err+=1
    errorv = err*100/z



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
from tkinter import *
import time
root = Tk()
root.title("BB84 Simulation (Eve)") 
icon = PhotoImage(file='dp.png')
root.iconphoto(True,icon)
root.update()
root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=1)
root.configure(bg='black')
root.geometry("500x500")  # Set window size
label1 = Label(root, text="BB84 Protocol with Eve", font=("Arial", 50),fg="white",bg="black")
label1.grid(row=0, column=0)# Center both vertically and horizontally 
l2= Label(root,text="We shall now see the BB84 Protocol in the Presence of an eavesdropper(Eve)",font=("Comic Sans",20),fg="red",bg="black")
b1=Button(root,text="Next",command=next,font=("Comic Sans",15),activebackground="black",activeforeground="white")
b1.place(relx=0.5, rely=1.0,anchor='sw')

alice = PhotoImage(file="Alice.png")
bob = PhotoImage(file="bob.png")
eve = PhotoImage(file="eve.png")

alicel = Label(root,image=alice,bg="black")
bobl = Label(root,image=bob,bg="black")
evel = Label(root,image=eve,bg="black")

bobpp = PhotoImage(file="Bobp.png")
alicepp = PhotoImage(file="Alicep.png")
alicepl = Label(root,image=alicepp,bg="black")
bobpl = Label(root,image=bobpp,bg="black")

l3 = Label(root,text="We will ignore all the cases where Alice uses different bases than Bob.\n We will prove that Eve can be detected",font=("Comic Sans",20),fg="red",bg="black")
l4 = Label(root,text="In this case Alice sends a random bit in a random basis,\n Eve measures in randomly chosen basis, she sends the bit she measures to Bob\n who inturn measures in randomly chosen basis",font=("Comic Sans",20),fg="red",bg="black")

l5 = Label(root,text="Case 1:- Alice sends 0 in the + basis and Eve measures in + basis Bob measures in + basis",font=("Arial", 20),fg="red",bg="black")
plus = Label(root,text="+",font=("Arial", 30),fg="red",bg="black")
plus2 = Label(root,text="+",font=("Arial", 30),fg="red",bg="black")
diag = Label(root,text="x",font=("Arial", 30),fg="red",bg="black")
diag2 = Label(root,text="x",font=("Arial", 30),fg="red",bg="black")
zinplus=PhotoImage(file="0inplus.png")
zerol = Label(root,image=zinplus,bg="black")
l6 = Label(root,text="Eve measures 0 in + basis and sends the same to Bob",font=("Comic Sans",15),fg="red",bg="black")
l7 = Label(root,text="Bob measures 0 in + basis and Eve is undetected",font=("Comic Sans",15),fg="red",bg="black")

l8 = Label(root,text="Case 2:- Alice sends 1 in the + basis and Eve measures in + basis Bob measures in + basis",font=("Arial", 20),fg="red",bg="black")
oinplus=PhotoImage(file="1inplus.png")
onel = Label(root,image=oinplus,bg="black")
l9 = Label(root,text="Eve measures 1 in + basis and sends the same to Bob",font=("Comic Sans",15),fg="red",bg="black")
l10 = Label(root,text="Bob measures 1 in + basis and Eve is undetected",font=("Comic Sans",15),fg="red",bg="black")

l11 = Label(root,text="Case 3:- Alice sends 1 in the x basis and Eve measures in x basis Bob measures in x basis",font=("Arial", 20),fg="red",bg="black")
oindiag=PhotoImage(file="1indiag.png")
onexl = Label(root,image=oindiag,bg="black")
l12 = Label(root,text="Eve measures 1 in x basis and sends the same to Bob",font=("Comic Sans",15),fg="red",bg="black")
l13 = Label(root,text="Bob measures 1 in x basis and Eve is undetected",font=("Comic Sans",15),fg="red",bg="black")

l14 = Label(root,text="Case 4:- Alice sends 0 in the x basis and Eve measures in x basis Bob measures in x basis",font=("Arial", 20),fg="red",bg="black")
zindiag=PhotoImage(file="0indiag.png")
zeroxl = Label(root,image=zindiag,bg="black")
l15 = Label(root,text="Eve measures 0 in x basis and sends the same to Bob",font=("Comic Sans",15),fg="red",bg="black")
l16 = Label(root,text="Bob measures 0 in x basis and Eve is undetected",font=("Comic Sans",15),fg="red",bg="black")

l17 = Label(root,text="Case 5:- Alice sends 0 in the + basis and Eve measures in x basis Bob measures in + basis",font=("Arial", 20),fg="red",bg="black")
ozindiag=PhotoImage(file="0n1indiag.png")
ozdiagl = Label(root,image=ozindiag,bg="black")
ozinplus=PhotoImage(file="0n1inplus.png")
ozplusl = Label(root,image=ozinplus,bg="black")
l18 = Label(root,text="Eve measures either 0 or 1 in x basis and sends the same to Bob",font=("Comic Sans",15),fg="red",bg="black")
l19 = Label(root,text="Bob measures either 0 or 1 in + basis and\n Eve may be detected",font=("Comic Sans",15),fg="red",bg="black")
l20 = Label(root,text="Case 6:- Alice sends 1 in the + basis and Eve measures in x basis Bob measures in + basis",font=("Arial", 20),fg="red",bg="black")

l21 = Label(root,text="Case 7:- Alice sends 0 in the x basis and Eve measures in + basis Bob measures in x basis",font=("Arial", 20),fg="red",bg="black")
l22 = Label(root,text="Case 8:- Alice sends 1 in the x basis and Eve measures in + basis Bob measures in x basis",font=("Arial", 20),fg="red",bg="black")
l23 = Label(root,text="Eve measures either 0 or 1 in + basis and sends the same to Bob",font=("Comic Sans",15),fg="red",bg="black")
l24 = Label(root,text="Bob measures either 0 or 1 in x basis and\n Eve may be detected",font=("Comic Sans",15),fg="red",bg="black")
tablel = PhotoImage(file="AEBtable.png")
aebl = Label(root,image=tablel,bg="black") 
legend = PhotoImage(file="legend.png")
legl = Label(root,image=legend,bg="black")  
l25 = Label(root,text="In half the cases the probability of Bob recieving the Bit\n Alice sent is 50%; the error rate of the raw keys are 25%",font=("Comic Sans",15),fg="red",bg="black")
teve = PhotoImage(file="texteve.png")
tevel = Label(root,image=teve,bg="black") 
l26 = Label(root,text="Click Next to start Simulation",font=("Comic Sans",30),fg="red",bg="black")
l27 = Label(root,text="Enter the number of bits to be sent 500 recomended",font=("Comic Sans",20),fg="red",bg="black") 
e = Entry(root,font=("Arial", 20),fg="red",bg="black")
l28 = Label(root,font=("Comic Sans",10),fg="red",bg="black")
l29 = Label(root,font=("Comic Sans",10),fg="red",bg="black")
l30 = Label(root,text="Alice sends the following bits-:",font=("Comic Sans",20),fg="red",bg="black")
l31 = Label(root,text="In the bases-: ",font=("Comic Sans",20),fg="red",bg="black")
lextra = Label(root,text="Using a randomizer-:",font=("Comic Sans",20),fg="red",bg="black")
l33 = Label(root,font=("Comic Sans",10),fg="red",bg="black")
l32 = Label(root,text="Bob measures in the following bases-:",font=("Comic Sans",20),fg="red",bg="black")
l34 = Label(root,font=("Comic Sans",10),fg="red",bg="black")
l35 = Label(root,text="Eve measures in the following bases-:",font=("Comic Sans",20),fg="red",bg="black")
l36 = Label(root,text="Eve intercepts the Bits sent by Alice and measures in her chosen bases-:",font=("Comic Sans",20),fg="red",bg="black")
l37 = Label(root,font=("Comic Sans",10),fg="red",bg="black")
l38 = Label(root,text="Eve now sends the bits as she measures them to Bob and in doing so introduces errors",font=("Comic Sans",20),fg="red",bg="black")
l39 = Label(root,font=("Comic Sans",10),fg="red",bg="black")
l40 = Label(root,text="Alice and Bob now converse traditionally to find out common bases",font=("Comic Sans",20),fg="red",bg="black")
l41 = Label(root,font=("Comic Sans",10),fg="red",bg="black")
l42 = Label(root,font=("Comic Sans",10),fg="red",bg="black")
l43 = Label(root,font=("Comic Sans",10),fg="red",bg="black")
l44 = Label(root,text="The Common bases are-:",font=("Comic Sans",20),fg="red",bg="black")
l45 = Label(root,text="Alice's Raw key-:",font=("Comic Sans",20),fg="red",bg="black")
l46 = Label(root,text="Bob's Raw key-:",font=("Comic Sans",20),fg="red",bg="black")
l47 = Label(root,font=("Comic Sans",10),fg="red",bg="black")
l48 = Label(root,font=("Comic Sans",10),fg="red",bg="black")
l49 = Label(root,text="Now Alice and Bob compare a small subset of their key publicly",font=("Comic Sans",20),fg="red",bg="black")
l50 = Label(root,font=("Comic Sans",10),fg="red",bg="black")
l51 = Label(root,font=("Comic Sans",10),fg="red",bg="black")
l52 = Label(root,text="Alice's Subset-:",font=("Comic Sans",20),fg="red",bg="black")
l53 = Label(root,text="Bob's Subset-:",font=("Comic Sans",20),fg="red",bg="black")
l54 = Label(root,text="The error is-:(%)",font=("Comic Sans",20),fg="red",bg="black")
l55 = Label(root,font=("Comic Sans",20),fg="red",bg="black")
l56 = Label(root,font=("Comic Sans",20),fg="red",bg="black")
l57 = Label(root,text="Lets assume that Alice and Bob dont compare their bits and Alice sends Bob a word",font=("Comic Sans",20),fg="red",bg="black")
l58 = Label(root,text = "Measures in + basis",font=("Comic Sans",20),fg="red",bg="black")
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
l96 = Label(root,text ="Because of Eve the data has been destroyed",font=("Comic Sans",20),fg="red",bg="black")
l95 = Label(root,font=("Comic Sans",20),fg="red",bg="black")
ty = Label(root,text="Thank You",font=("Comic Sans",50),fg="red",bg="black")
aman = Label(root,text="-Aman Tallur",font=("Comic Sans",20),fg="red",bg="black")
root.mainloop()