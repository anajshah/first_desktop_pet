import pyautogui
import random
import tkinter as tk

cycle = 0
check = 1
idle_num = [1, 2, 3, 4]
event_number = random.randrange(1, 6, 1)
impath = "image/"

window = tk.Tk()

window_width = 1200
window_height = 1200
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

# Calculate perfect center coordinates
center_x = int((screen_width / 2) - (window_width / 2))
center_y = int((screen_height / 2) - (window_height / 2))


def event(cycle, check, event_number):
    if event_number in idle_num:
        check = 0
        window.after(400, update, cycle, check, event_number)
    elif event_number == 5:
        check = 1
        window.after(100, update, cycle, check, event_number)


def gif_work(cycle, frames, event_number, first_num, last_num):
    if cycle < len(frames) - 1:
        cycle += 1
    else:
        cycle = 0
        event_number = random.randrange(first_num, last_num + 1, 1)
    return cycle, event_number


def update(cycle, check, event_number):
    if check == 0:
        frame = idle[cycle]
        cycle, event_number = gif_work(cycle, idle, event_number, 1, 5)

    elif check == 1:
        frame = idle_to_sleep[cycle]
        cycle, event_number = gif_work(cycle, idle_to_sleep, event_number, 1, 5)

    window.geometry(f"{window_width}x{window_height}+{center_x}+{center_y}")
    label.configure(image=frame)
    window.after(1, event, cycle, check, event_number)


idle = [
    tk.PhotoImage(file=impath + "two.gif", format="gif -index %i" % (i))
    for i in range(2)
]
idle_to_sleep = [
    tk.PhotoImage(file=impath + "three.gif", format="gif -index %i" % (i))
    for i in range(14)
]

window.config(bg="black") 
window.overrideredirect(True)

label = tk.Label(window, bd=0, bg="black")
label.pack()

window.after(1, update, cycle, check, event_number)
window.mainloop()



















# import pyautogui

# import random

# import tkinter as tk

# from PIL import Image, ImageTk, ImageSequence



# screen_width, screen_height = pyautogui.size()



# PET_SIZE = 60



# x = int((screen_width / 2) - (PET_SIZE / 2))

# y = int((screen_height / 2) - (PET_SIZE / 2))



# cycle = 0

# check = 0

# impath = 'image/'



# # random to gives 90% chance for 2 and 10% for 3

# def get_next_event():

# return random.choices([2, 3], weights=[9, 1])[0]



# event_number = get_next_event()





# # tkinter nonsense

# def event(cycle, check, event_number, x):

# if event_number == 2:

# check = 0

# window.after(400, update, cycle, check, event_number, x)

# elif event_number == 3:

# check = 1

# window.after(400, update, cycle, check, event_number, x)



# # gif runner

# def gif_work(cycle, frames):

# if cycle < len(frames) - 1:

# cycle += 1

# next_event = event_number

# else:

# cycle = 0

# next_event = get_next_event()

# return cycle, next_event



# def update(cycle, check, event_number, x):

# print(f"Looping! Current Artwork: {2 if check == 0 else 3} | Frame: {cycle}")

# # 2

# if check == 0:

# frame = artwork_2[cycle]

# cycle, event_number = gif_work(cycle, artwork_2)

# # 3

# elif check == 1:

# frame = artwork_3[cycle]

# cycle, event_number = gif_work(cycle, artwork_3)



# window.geometry(f'{PET_SIZE}x'{PET_SIZE}+{x}+{y})

# label.configure(image=frame)

# window.after(1, event, cycle, check, event_number, x)





# window = tk.Tk()





# artwork_2 = load_and_resize_gif(impath + 'Untitled_Artwork 2.gif', PET_SIZE)

# artwork_3 = load_and_resize_gif(impath + 'Untitled_Artwork 3.gif', PET_SIZE)



# #artwork_2 = [tk.PhotoImage(file=impath + 'Untitled_Artwork 2.gif', format='gif -index %i' % (i)).subsample(2) for i in range(2)]

# #artwork_3 = [tk.PhotoImage(file=impath + 'Untitled_Artwork 3.gif', format='gif -index %i' % (i)).subsample(2) for i in range(14)]



# window.overrideredirect(True)



# #window.wm_attributes('-transparent', True)



# label = tk.Label(window, bd=0)

# label.pack()



# window.after(1, update, cycle, check, event_number, x)

# window.mainloop()