
from tkinter import *
from tkinter import messagebox
from password import generate_password
import pyperclip
import json


# ----------------------------GENERATE PASSWORD------------------------------#

def insert_password():
    generated_password = generate_password()
    password_input.delete(0, END)
    password_input.insert(0, generated_password)
    pyperclip.copy(generated_password)


# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    website = website_input.get()
    email = email_input.get()
    password = password_input.get()
    new_data = {
        website: {
            "email": email,
            "password": password,
        }
    }

    if len(website) == 0 or len(password) == 0:
        messagebox.showwarning(title="Oops", message="Please don't leave any fields empty!")
        return

    else:
        try:
            with open("data.json", "r") as data_file:
                data = json.load(data_file)
        except FileNotFoundError:
             data = {}
        except json.JSONDecodeError:
            data = {}
        data.update(new_data)

        with open("data.json", "w") as data_file:
         json.dump(data, data_file, indent=4)

        website_input.delete(0, END)
        password_input.delete(0, END)

def find_password():
    website = website_input.get()
    try:
        with open("data.json", "r") as data_file:
            data = json.load(data_file)
    except FileNotFoundError:
            messagebox.showinfo(title="Error", message="No Data File Found")
    else:
        if website in data:
            password = data[website]["password"]
            email = data[website]["email"]
            messagebox.showinfo(title="Your Data", message=f"Email: {email} | Password: {password}")
        else:
            messagebox.showinfo(title="Error", message=f"No Data For {website} Found")

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50, bg="white")

# Logo
canvas = Canvas(width=200, height=200, bg="white", highlightthickness=0)
logo_img = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=logo_img)
canvas.grid(row=0, column=0, columnspan=3, pady=20)

# Website
website_label = Label(window, text="Website:", bg="white")
website_label.grid(row=1, column=0, sticky="E")
website_input = Entry(width=21)
website_input.focus()
website_input.grid(row=1, column=1, sticky="EW")

# Search Button
search_button = Button(window, width=10 ,text="Search", command=find_password)
search_button.grid(row=1, column=2, sticky="EW")

# Email/Username
email_label = Label(window, text="Email/Username:", bg="white")
email_label.grid(row=2, column=0, sticky="E")
email_input = Entry(width=35)
email_input.grid(row=2, column=1, columnspan=2, sticky="EW")
email_input.insert(0, "example@gmail.com")

# Password
password_label = Label(window, text="Password:", bg="white")
password_label.grid(row=3, column=0, sticky="E")
password_input = Entry(width=21)
password_input.grid(row=3, column=1, sticky="EW")

# Generate Password Button
generate_button = Button(window, text="Generate Password", command=insert_password)
generate_button.grid(row=3, column=2, sticky="EW")

# Add Button
add_button = Button(window, text="Add", width=36, command=save)
add_button.grid(row=4, column=1, columnspan=2, sticky="EW", pady=5)

window.mainloop()