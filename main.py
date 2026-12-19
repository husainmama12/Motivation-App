#import pyperclipp
from api_test import get_quote
import tkinter
main_window=tkinter.Tk()

main_window.title("Motivational App")
main_window.geometry("1000x1000")
main_window.configure(bg="beige")
main_label=tkinter.Label(
    main_window,
    text="Welcome To Motivation App!!",
    font=("Playfair Display",25),
    fg="black",
    bg="beige",
)  
second_label=tkinter.Label(
    main_window,
    text=""
    )
main_label.pack(expand=True)
second_label.pack(expand=True)


def get_motivation():
    quote, author = get_quote()
    second_label.config(
        text=f'"{quote}"\n\n- {author}'
    )

Button=tkinter.Button(
    text="GET MOTIVATION!", 
    command=get_motivation  
)
Button.pack(expand=True)

new_quote_button=tkinter.Button(
    text="NEW QUOTE",
    command=get_motivation,
)    
new_quote_button.pack(expand=True)    



def copy_motivation():
   
    main_window.clipboard_append(second_label.cget("text"))
    main_window.update()


copy_quote = tkinter.Button(
    text="Copy Quote",
    command=copy_motivation
)
copy_quote.pack(expand=True)


main_window.mainloop()



