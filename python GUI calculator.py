# !!! The python GUI calculator !!!!

from tkinter import *
import math

root=Tk()
root.title('Calculator')
root.config(bg='slategrey') #bg colour
root.geometry('770x400+100+100')

entryfield=Entry(root,font=('Roboto',20,'bold'),bg='gainsboro',bd=5,relief=GROOVE, width=40) #colour also change here!!
entryfield.grid(row=0,column=0, columnspan=8)

botton_text_list = ["c","CE","√","+","π","cosθ","tanθ","sinθ",
                    "1","2","3","-","2π","cosh","tanh","sinh",
                    "4", "5", "6", "*", chr(8731),"x\u02b8","x\u00B3","x\u00B2",
                    "7","8","9",chr(247),"ln","deg","rad","e",
                    "0",".","%","=","log","(", ")","X!"]

def click(value):
      ex= entryfield.get()
      answer=''
      
      if value=='c':
            ex=ex[0:len(ex)-1]
            entryfield.delete(0,END)
            entryfield.insert(0,ex)
            return
            
      elif value=='CE':
            entryfield.delete(0,END)
            
      elif value=='√':
            answer=math.sqrt(eval(ex))
            
      elif value=='π':
        answer=math.pi 
      
      elif value=='cosθ':
       answer=math.cos(math.radians(eval(ex)))
       
      elif value=='tanθ':
        answer=math.tan(math.radians(eval(ex)))
            
      elif value=='sinθ':
        answer=math.sin(math.radians(eval(ex)))
        
      elif value=='2π':
            answer=2*math.pi
            
      elif value=='cosh':
            answer=math.cosh(eval(ex))     
            
      elif value=='tanh':
            answer=math.tanh(eval(ex))
            
      elif value=='sinh':
            answer=math.sinh(eval(ex))
                         
      elif value == chr(8731):
            answer=eval(ex)**(1/3)
      
      elif value == 'x\u02b8':
            entryfield.insert(END, '**')
            
      elif value == 'x\u00B3':
            answer= eval(ex) ** 3
            
      elif value == 'x\u00B2':
            answer = eval(ex) ** 2
            
      elif value == 'ln':
            answer=math.log2(eval(ex))
            
      elif value == 'deg':
            answer= math.degrees(eval(ex))
            
      elif value == 'rad':
            answer = math.radians(eval(ex))
            
      elif value == 'e':
            answer = math.e
            
      elif value== 'log':
            answer= math.log10(eval(ex))
            
      elif value== 'X!':
            answer= math.factorial(ex)
      
      elif value== chr(247):
            entryfield.insert(END, "/")
            return
            
      elif value== '=':
            answer=eval(ex)
            
      else:
            entryfield.insert(END, value)
            return
            
      entryfield.delete(0,END) 
      entryfield.insert(0,answer) 
      
rowvalue=1
columnvalue=0
for i in botton_text_list:

  button=Button(root,width=5,height=2,relief=GROOVE,text=i,bg='silver',fg='black',font=('Roboto',20,'bold'),
              activebackground='lightgrey',command=lambda button=i:click(button))
  button.grid(row=rowvalue,column=columnvalue,pady=1)
  columnvalue+=1
  if columnvalue>7:
      rowvalue+=1
      columnvalue=0
      
root.mainloop()