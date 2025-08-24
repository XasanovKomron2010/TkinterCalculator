import tkinter
import math

root = tkinter.Tk()
root.geometry('300x300')
root.title("Calculator")
RESULT = tkinter.StringVar()

time = None

def digit_click(value: str):
    pon = RESULT.get()
    pon+=value
    RESULT.set(pon)

def non_digit_click(value: str):
    global time
    if time != None and value == '=':
        pon = RESULT.get()
        pon = pon.split(time)
        if time == '+':
            RESULT.set(int(pon[0])+int(pon[1]))
        elif time == '-':
            RESULT.set(int(pon[0])-int(pon[1]))
        elif time == '/':
            RESULT.set(round(int(pon[0])/int(pon[1])))
        elif time == 'x':
            RESULT.set(int(pon[0])*int(pon[1]))
        time = None
    elif time != None:
        print('Normalnilashilu')
    else:
        if value == 'c' or value == 'ce':
            RESULT.set('')
        elif value == '√':
            pon = RESULT.get().split('V')
            RESULT.set(round(math.sqrt(int(pon[0]))))
        else:
            pon = RESULT.get()
            pon+=value
            RESULT.set(pon)
            time = value

def btn_maker(value: str, roww: str, columnn:str):
    if value.isdigit():
        def clicker():
            digit_click(value)
        btn = tkinter.Button(frame1, text=value, bg='black', fg='white', font=("Arial", 16, "bold"), command=clicker, padx=15, pady=5)
    else:
        def clicker():
            non_digit_click(value)
        btn = tkinter.Button(frame1, text=value, bg='aqua', fg='black', font=("Arial", 16, "bold"), command=clicker, padx=15, pady=5)
    btn.grid(row=roww, column=columnn)

entry = tkinter.Entry(root, bg='grey', highlightbackground='black', fg='white', highlightcolor='grey', font=("Arial", 16, "bold"), width=25, state='disabled', textvariable=RESULT)
entry.grid(column=0, row=0)

frame1=tkinter.Frame(root,width=500,height=400)
frame1.grid(column=0, row=1)

btn_maker('c','0','0')
btn_maker('ce','0','1')
btn_maker('√','0','2')
btn_maker('+','0','3')

btn_maker('7','1','0')
btn_maker('8','1','1')
btn_maker('9','1','2')
btn_maker('-','1','3')

btn_maker('4','2','0')
btn_maker('5','2','1')
btn_maker('6','2','2')
btn_maker('x','2','3')

btn_maker('1','3','0')
btn_maker('2','3','1')
btn_maker('3','3','2')
btn_maker('/','3','3')

btn_maker('0','4','0')
btn_maker('=','4','3')


root.mainloop()