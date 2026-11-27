import customtkinter as ctk
import tkinter
from tkinter import messagebox


window = ctk.CTk()
window.geometry("720x520")
window.title("Student Management System")
#----------------------------------------------------------------------------------------------------------------------- Functions
def home():
    enroll_screen.pack_forget()
    home_screen.pack()

def enroll():
    home_screen.pack_forget()
    enroll_screen.pack()


#----------------------------------------------------------------------------------------------------------------------- Navigation Frame
navigation_frame = ctk.CTkFrame(window)
navigation_frame.pack(side = "left", fill = "y", pady = 50)

home_button = ctk.CTkButton(navigation_frame, text = "Home", command = home)
home_button.grid(row = 0, column = 0, padx = 15, pady = 15)

enroll_button = ctk.CTkButton(navigation_frame, text = "Enroll a student", command = enroll)
enroll_button.grid(row = 1, column = 0)


#----------------------------------------------------------------------------------------------------------------------- Content Frame
content_frame = ctk.CTkFrame(window)
content_frame.pack(fill = "y", pady = 25)

#- -     -    -- -     -    -- -     -    -- -     -    -- -     -    -- -     -    -- -     -    -- -     - Home screen
home_screen = ctk.CTkFrame(content_frame)
home_screen.pack()

def save_nickname():
    nickname = nickname_entry.get().strip().title()

    if nickname == "":
        messagebox.showerror(
            "Setting up nickname failed.",
            "Please input your nickname."
        )
        return
    messagebox.showinfo(
        "Success!",
        f"Hello {nickname}!"
    )
    welcome_label.configure(text = f"\nWelcome {nickname}!", font = ("Georgia", 24, "bold"))

    nickname_label.destroy()
    nickname_entry.destroy()
    nickname_save_button.destroy()



home_header = ctk.CTkLabel(home_screen, text = "Student Management System", font = ("Times new Roman", 36, "bold"))
home_header.grid(row = 0, column = 0, columnspan = 3, padx = 15)

welcome_label = ctk.CTkLabel(home_screen, text = "\nWelcome!", font = ("Georgia", 24, "bold"))
welcome_label.grid(row = 1, column = 0, columnspan = 3, sticky = "w", padx = 15)

nickname_label = ctk.CTkLabel(home_screen, text = "\nSet your special nickname:\n", font = ("Georgia", 12, "bold"))
nickname_label.grid(row = 2, column = 0, sticky = "w", padx = 15)

nickname_entry = ctk.CTkEntry(home_screen)
nickname_entry.grid(row = 2, column = 1, sticky = "w", padx = 15)

nickname_save_button = ctk.CTkButton(home_screen, text = "Set nickname", command = save_nickname)
nickname_save_button.grid(row = 3, column = 1, sticky = "w", padx = 15)

home_label = ctk.CTkLabel(home_screen, text = "\n\n\nFeatures:\n"
                                                  "Enroll students\n"
                                                  "View student's information\n\n"
                                                  "SOON! Features:\n"
                                                  "Edit student's information", font = ("Arial", 12, "bold"))
home_label.grid(row = 4, column = 0, sticky = "w", padx = 15)



#- -     -    -- -     -    -- -     -    -- -     -    -- -     -    -- -     -    -- -     -    -- -     - enrolling screen
enroll_screen = ctk.CTkFrame(content_frame)

def enroll_student():
    name = name_entry.get().strip()
    age = age_entry.get().strip()
    grade_level = grade_level_entry.get().strip()
    section = section_entry.get().strip()
    lrn = lrn_entry.get().strip()

    if name == "" and age == "" and grade_level == "" and section == "" and lrn == "":
        messagebox.showwarning(
            "Enrolling Failed",
            "Please input the student's information."
        )
        return
    elif name == "" or age == "" or grade_level == "" or section == "" or lrn == "":
        messagebox.showwarning(
            "Enrolling Failed",
            "Please fill in the remaining blanks."
        )
        return

# --------------------------------------------------------------------------------------------------------------------------------
    else:
        try:
            age = int(age)

        except ValueError:
            messagebox.showwarning(
                    "Enrolling Failed",
                    "Age must be digits."
                )
            age_entry.delete(0, "end")
            return
#--------------------------------------------------------------------------------------------------------------------------------
        try:
            grade_level = int(grade_level)

        except ValueError:
            messagebox.showwarning(
                "Enrolling Failed",
                "Grade level must be digits."
            )
            grade_level_entry.delete(0, "end")
            return
#--------------------------------------------------------------------------------------------------------------------------------
        try:
            lrn = int(lrn)

        except ValueError:
            messagebox.showwarning(
                "Enrolling Failed",
                "LRN must be integer."
            )
            lrn_entry.delete(0, "end")
            return



#-------------------------------------------------------------------------------------------------------------------------------------


#   CONTINUE TO FINISH HERE


#--------------------------------------------------------------------------------------------------------------------------------






enroll_header = ctk.CTkLabel(enroll_screen, text = "Enroll a New Student", font = ("Times new Roman", 50, "bold"))
enroll_header.grid(row = 0, column = 0, columnspan = 3, padx = 15, sticky = "w")

name_label = ctk.CTkLabel(enroll_screen, text = "Name:", font = ("Arial", 16))
age_label = ctk.CTkLabel(enroll_screen, text = "Age:", font = ("Arial", 16))
grade_level = ctk.CTkLabel(enroll_screen, text = "Grade Level:", font = ("Arial", 16))
section_label = ctk.CTkLabel(enroll_screen, text = "Section:", font = ("Arial", 16))
lrn_label = ctk.CTkLabel(enroll_screen, text = "LRN:", font = ("Arial", 16))

name_entry = ctk.CTkEntry(enroll_screen)
age_entry = ctk.CTkEntry(enroll_screen)
grade_level_entry = ctk.CTkEntry(enroll_screen)
section_entry = ctk.CTkEntry(enroll_screen)
lrn_entry = ctk.CTkEntry(enroll_screen)

name_label.grid(row = 1, column = 0)
age_label.grid(row = 2, column = 0)
grade_level.grid(row = 3, column = 0)
section_label.grid(row = 4, column = 0)
lrn_label.grid(row = 5, column = 0)

name_entry.grid(row = 1, column = 1)
age_entry.grid(row = 2, column = 1)
grade_level_entry.grid(row = 3, column = 1)
section_entry.grid(row = 4, column = 1)
lrn_entry.grid(row = 5, column = 1)

enroll_student_button = ctk.CTkButton(enroll_screen, text = "Enroll Student", command = enroll_student)
enroll_student_button.grid(row = 6, column = 0, columnspan = 2, sticky = "we", padx = 30, pady = 15)


window.mainloop()


# Transferring it into customtkinter for modernized look
