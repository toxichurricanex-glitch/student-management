import customtkinter as ctk
import tkinter
from tkinter import messagebox

window = ctk.CTk()
window.geometry("720x520")
window.title("Student Management System")


# ----------------------------------------------------------------------------------------------------------------------- Class
class Student:
    def __init__(self, name, age, grade_level, section, lrn):
        self.name = name
        self.age = age
        self.grade_level = grade_level
        self.section = section
        self.lrn = lrn


students = []
student_labels = []


# ----------------------------------------------------------------------------------------------------------------------- Functions
def home():
    enrollees_screen.pack_forget()
    enroll_screen.pack_forget()
    home_screen.pack(fill = "both", expand = True)


def enroll():
    enrollees_screen.pack_forget()
    home_screen.pack_forget()
    enroll_screen.pack(fill = "both", expand = True)


def enrollees():
    home_screen.pack_forget()
    enroll_screen.pack_forget()
    enrollees_screen.pack(fill = "both", expand = True)


    for student in student_labels:
        student.destroy()

    student_labels.clear()

    row = 1
    for student in students:
        student_info = ctk.CTkLabel(enrollees_scrollable_frame, text=f"Name: {student.name}\n"
                                                           f"Age: {student.age}\n"
                                                           f"Grade Level: {student.grade_level}\n"
                                                           f"Section: {student.section}\n"
                                                           f"LRN: {student.lrn}",
                                    justify = "left")

        student_info.grid(row=row, column=0, sticky="w")
        student_labels.append(student_info)
        row += 1


# ----------------------------------------------------------------------------------------------------------------------- Navigation Frame
navigation_frame = ctk.CTkFrame(window)
navigation_frame.pack(side="left", fill="y", pady=50, padx = 5)

home_button = ctk.CTkButton(navigation_frame, text="Home", command=home)
home_button.grid(row=0, column=0, padx=15, pady=15)

enroll_button = ctk.CTkButton(navigation_frame, text="Enroll a student", command=enroll)
enroll_button.grid(row=1, column=0)

enrollees_button = ctk.CTkButton(navigation_frame, text="Enrollees", command=enrollees)
enrollees_button.grid(row=2, column=0, pady=15, padx=15)

# ----------------------------------------------------------------------------------------------------------------------- Content Frame
content_frame = ctk.CTkFrame(window)
content_frame.pack(pady = 30, padx = 5, fill = "both", expand = True)

# - -     -    -- -     -    -- -     -    -- -     -    -- -     -    -- -     -    -- -     -    -- -     - Home screen
home_screen = ctk.CTkScrollableFrame(content_frame)
home_screen.pack(fill = "both", expand = True)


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
    welcome_label.configure(text=f"\nWelcome {nickname}!", font=("Georgia", 24, "bold"))

    nickname_label.destroy()
    nickname_entry.destroy()
    nickname_save_button.destroy()


home_header = ctk.CTkLabel(home_screen, text="Student Management System", font=("Times new Roman", 36, "bold"))
home_header.grid(row=0, column=0, columnspan=3, padx=15)

welcome_label = ctk.CTkLabel(home_screen, text="\nWelcome!", font=("Georgia", 24, "bold"))
welcome_label.grid(row=1, column=0, columnspan=3, sticky="w", padx=15)

nickname_label = ctk.CTkLabel(home_screen, text="\nSet your special nickname:\n", font=("Georgia", 12, "bold"))
nickname_label.grid(row=2, column=0, sticky="w", padx=15)

nickname_entry = ctk.CTkEntry(home_screen)
nickname_entry.grid(row=2, column=1, sticky="w", padx=15)

nickname_save_button = ctk.CTkButton(home_screen, text="Set nickname", command=save_nickname)
nickname_save_button.grid(row=3, column=1, sticky="w", padx=15)

home_label = ctk.CTkLabel(home_screen, text="\n\n\nFeatures:\n"
                                            "Enroll students\n"
                                            "View student's information\n\n"
                                            "SOON! Features:\n"
                                            "Edit student's information", font=("Arial", 12, "bold"),
                          justify = "left")
home_label.grid(row=4, column=0, sticky="w", padx=15)

# - -     -    -- -     -    -- -     -    -- -     -    -- -     -    -- -     -    -- -     -    -- -     - enrolling screen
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
        # --------------------------------------------------------------------------------------------------------------------------------
        try:
            grade_level = int(grade_level)

        except ValueError:
            messagebox.showwarning(
                "Enrolling Failed",
                "Grade level must be digits."
            )
            grade_level_entry.delete(0, "end")
            return
        # --------------------------------------------------------------------------------------------------------------------------------

        if age < 0:
            messagebox.showwarning(
                "Enrolling Failed",
                "Age cannot be negative."
            )
            age_entry.delete(0, "end")
            return

        if grade_level <= 6:
            messagebox.showwarning(
                "Enrolling Failed",
                "This is a highschool, please make sure your inputs are correct."
            )
            grade_level_entry.delete(0, "end")
            return

        if not lrn.isdigit():
            messagebox.showwarning(
                "Enrolling Failed",
                "LRN must be integer."
            )
            lrn_entry.delete(0, "end")
            return

        if len(lrn) != 12:
            messagebox.showwarning(
                "Enrolling Failed",
                "Please ensure that the LRN is correct."
            )
            lrn_entry.delete(0, "end")
            return

        students.append(Student(name, age, grade_level, section, lrn))
        messagebox.showinfo(
            "Enrolling Success",
            f"{name.title()} is Enrolled! Congratulations."
        )
        name_entry.delete(0, "end")
        age_entry.delete(0, "end")
        grade_level_entry.delete(0, "end")
        section_entry.delete(0, "end")
        lrn_entry.delete(0, "end")


enroll_header = ctk.CTkLabel(enroll_screen, text="Enroll a New Student", font=("Times new Roman", 50, "bold"))
enroll_header.grid(row=0, column=0, columnspan=3, padx=15, sticky="w")

name_label = ctk.CTkLabel(enroll_screen, text="Name:", font=("Arial", 16))
age_label = ctk.CTkLabel(enroll_screen, text="Age:", font=("Arial", 16))
grade_level_label = ctk.CTkLabel(enroll_screen, text="Grade Level:", font=("Arial", 16))
section_label = ctk.CTkLabel(enroll_screen, text="Section:", font=("Arial", 16))
lrn_label = ctk.CTkLabel(enroll_screen, text="LRN:", font=("Arial", 16))

name_entry = ctk.CTkEntry(enroll_screen)
age_entry = ctk.CTkEntry(enroll_screen)
grade_level_entry = ctk.CTkEntry(enroll_screen)
section_entry = ctk.CTkEntry(enroll_screen)
lrn_entry = ctk.CTkEntry(enroll_screen)

name_label.grid(row=1, column=0)
age_label.grid(row=2, column=0)
grade_level_label.grid(row=3, column=0)
section_label.grid(row=4, column=0)
lrn_label.grid(row=5, column=0)

name_entry.grid(row=1, column=1)
age_entry.grid(row=2, column=1)
grade_level_entry.grid(row=3, column=1)
section_entry.grid(row=4, column=1)
lrn_entry.grid(row=5, column=1)

enroll_student_button = ctk.CTkButton(enroll_screen, text="Enroll Student", command=enroll_student)
enroll_student_button.grid(row=6, column=0, columnspan=2, sticky="we", padx=30, pady=15)

# - -     -    -- -     -    -- -     -    -- -     -    -- -     -    -- -     -    -- -     -    -- -     - enrollees screen
enrollees_screen = ctk.CTkFrame(content_frame)
enrollees_screen.grid_rowconfigure(1, weight=1)
enrollees_screen.grid_columnconfigure(0, weight=1)

enrollees_header = ctk.CTkLabel(enrollees_screen, text="Enrolled Students", font=("Times new Roman", 64, "bold"))
enrollees_header.grid(row=0, column=0, columnspan=3)

enrollees_scrollable_frame = ctk.CTkScrollableFrame(enrollees_screen)
enrollees_scrollable_frame.grid(row=1, column=0, sticky="nsew", padx = 10, pady = 15)

window.mainloop()


#added scrollable frame for enrollees screen
