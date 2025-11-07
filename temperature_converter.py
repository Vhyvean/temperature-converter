#Import the Tkinter moduele
import tkinter as tk

#Function to convert Fahrenheit to Celsius
def fahrenheit_to_celsius():
    try:
        fahrenheit = float(ent_temperature.get())  #Get input and convert to float
        celsius = (fahrenheit - 32) * 5/9          #Formula for conversion
        lbl_result["text"] = f"Temperature in Celsius: {round(celsius, 2)} \N{DEGREE CELSIUS}"  #Display result rounded to 2 decimals
    except ValueError:
        lbl_result["text"] = "Invalid input!"  #Handles invalid entries

#Create the main window
window = tk.Tk()
window.title("Temperature Converter")  #Set window title
window.resizable(width=False, height=False)  #Disable window resizing

#Create a frame for entry and label
frm_entry = tk.Frame(master=window)

#Entry widget for Fahrenheit input
ent_temperature = tk.Entry(master=frm_entry, width=10)

#Label showing Fahrenheit symbol
lbl_temp = tk.Label(master=frm_entry, text="\N{DEGREE FAHRENHEIT}")

#Arrange the entry and label using grid
ent_temperature.grid(row=0, column=0, sticky="e")
lbl_temp.grid(row=0, column=1, sticky="w")

#Button to trigger conversion
btn_convert = tk.Button(master=window, text="\N{RIGHTWARDS BLACK ARROW}", command=fahrenheit_to_celsius)

#Label to display the Celsius result
lbl_result = tk.Label(master=window, text="Temperature in Celsius:")

#Arrange everything in the window
frm_entry.grid(row=0, column=0, padx=10)
btn_convert.grid(row=0, column=1, pady=10)
lbl_result.grid(row=0, column=2, padx=10)

#Start the Tkinter event loop
window.mainloop()