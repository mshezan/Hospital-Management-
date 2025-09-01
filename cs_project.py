import mysql.connector
import tkinter as tk
from tkinter import *
from tkinter import messagebox
from tkinter.font import Font
from tkinter import ttk
import customtkinter as ctk
root=ctk.CTk()
root.title("Hospital managament system")
root.geometry("540x440")
mydb=mysql.connector.connect(host="localhost",user="root",password="92896868")
cursor=mydb.cursor(buffered=True)
cursor.execute("create database if not exists hospital_management")
cursor.execute("use hospital_management")
cursor.execute("""create table if not exists 
                login(employeeid int not null,
                employeename varchar(30) not null,
                position varchar(30) not null,
                username varchar(12) not null,
                password varchar(10) not null,
                primary key(username))""")
cursor.execute("""create table if not exists 
               patientdetails(aadharno varchar(12) not null,
               name varchar(25) not null, age int not null,
               gender varchar(25) not null,bloodgroup varchar(25) not null,
               phoneno varchar(10) not null,email varchar(45) not null, 
               primary key(aadharno))""")
cursor.execute("""CREATE TABLE IF NOT EXISTS
               doctordetails (empid INT NOT NULL,
               name VARCHAR(50) NOT NULL,
               age INT NOT NULL,
               gender VARCHAR(10) NOT NULL,
               specialization VARCHAR(50) NOT NULL,
               phoneno VARCHAR(10),
               email VARCHAR(50) NOT NULL,
               PRIMARY KEY (empid))""")
mydb.commit()

def login_after_signup():
    global loginwindow_temp  

    loginwindow_temp = ctk.CTkFrame(master=root,fg_color='transparent')
    loginwindow_temp.pack()

    login_label = ctk.CTkLabel(master=loginwindow_temp, text='Login', font=("Helvetica", 24,'bold'))
    username_label = ctk.CTkLabel(master=loginwindow_temp, text='Username', font=("Helvetica", 14,'bold'))
    username_entry = ctk.CTkEntry(master=loginwindow_temp, width=200,placeholder_text='Enter your username')
    password_label = ctk.CTkLabel(master=loginwindow_temp, text='Password', font=("Helvetica", 14,'bold'))
    password_entry = ctk.CTkEntry(master=loginwindow_temp, show="*", width=200,placeholder_text='Enter your password')

    login_button = ctk.CTkButton(master=loginwindow_temp, text='Login', command=login,font=("Helvetica", 14,'bold'))
    signup_button = ctk.CTkButton(master=loginwindow_temp, text='Create Account', command=signup,font=("Helvetica", 14,'bold'))

    login_label.grid(row=0, column=0, columnspan=2, pady=10)
    username_label.grid(row=1, column=0, padx=10,pady=2, sticky='w')
    username_entry.grid(row=2, column=0, padx=10,pady=2, sticky='w')
    password_label.grid(row=3, column=0, padx=10,pady=2, sticky='w')
    password_entry.grid(row=4, column=0, padx=10,pady=2, sticky='w')
    login_button.grid(row=6, column=0, columnspan=2, pady=10)
    signup_button.grid(row=7, column=0, columnspan=2, pady=5)

def login():
    global cursor
    global username
    mydb=mysql.connector.connect(host="localhost",user="root",password="92896868")
    cursor=mydb.cursor(buffered=True)
    cursor.execute("use hospital_management")

    username=username_entry.get()
    password=password_entry.get()

    cursor.execute(f"select password from login where username='{username}'")
    result=cursor.fetchone()

    if result[0]==password:
        messagebox.showinfo(title='sucessfull',message='login succesful')
        homepage()
    else:
        messagebox.showerror(title='failed',message='login failed')
        loginwindow.destroy()
        login_after_signup()
    mydb.commit()

def signup():
    global cursor
    global id_entry
    global name_entry
    global position_entry
    global newusername_entry
    global newpassword_entry
    global signup_window
    global loginwindow

    loginwindow.destroy()
    

    signup_window = ctk.CTkFrame(master=root, width=350, height=400, corner_radius=10)
    signup_window.pack(pady=20, padx=20)

    login_label = ctk.CTkLabel(signup_window, text='Sign up', font=("Arial", 24))
    id_label = ctk.CTkLabel(signup_window, text='Enter ID', font=("Arial", 14))
    id_entry = ctk.CTkEntry(signup_window, width=200)

    name_label = ctk.CTkLabel(signup_window, text='Enter name', font=("Arial", 14))
    name_entry = ctk.CTkEntry(signup_window, width=200)

    position_label = ctk.CTkLabel(signup_window, text='Enter position', font=("Arial", 14))
    position_entry = ctk.CTkEntry(signup_window, width=200)

    newusername_label = ctk.CTkLabel(signup_window, text='Enter username', font=("Arial", 14))
    newusername_entry = ctk.CTkEntry(signup_window, width=200)

    newpassword_label = ctk.CTkLabel(signup_window, text='Enter password', font=("Arial", 14))
    newpassword_entry = ctk.CTkEntry(signup_window, show="*", width=200)

    signup_button = ctk.CTkButton(signup_window, text='Sign up', command=employeesignup)

    login_label.grid(row=0, column=0, columnspan=2, pady=10)
    id_label.grid(row=1, column=0, padx=10, pady=10, sticky='e')
    id_entry.grid(row=1, column=1, padx=10, pady=10)
    
    name_label.grid(row=2, column=0, padx=10, pady=10, sticky='e')
    name_entry.grid(row=2, column=1, padx=10, pady=10)
    
    position_label.grid(row=3, column=0, padx=10, pady=10, sticky='e')
    position_entry.grid(row=3, column=1, padx=10, pady=10)
    
    newusername_label.grid(row=4, column=0, padx=10, pady=10, sticky='e')
    newusername_entry.grid(row=4, column=1, padx=10, pady=10)
    
    newpassword_label.grid(row=5, column=0, padx=10, pady=10, sticky='e')
    newpassword_entry.grid(row=5, column=1, padx=10, pady=10)
    
    signup_button.grid(row=6, column=0, columnspan=2, pady=20)
    
def employeesignup():
    global cursor
    mydb=mysql.connector.connect(host="localhost",user="root",password="92896868")
    cursor=mydb.cursor(buffered=True)
    cursor.execute("use hospital_management")

    id=id_entry.get()
    name=name_entry.get()
    position=position_entry.get()
    username=newusername_entry.get()
    temppassword=newpassword_entry.get()

    cursor.execute("insert into login values('"+str(id)+"','"+name+"','"+position+"','"+str(username)+"','"+str(temppassword)+"')")

    messagebox.showinfo(title='sucess',message='signup successful,login with the username and password you have created!')
    signup_window.destroy()
    login_after_signup()
    mydb.commit()


def homepage():
    global mainframe
    global titleframe
    global username
    username = username_entry.get()
    root.destroy()

    homepage = ctk.CTk()
    homepage.geometry('1080x642')
    homepage.title("Hospital Management System")

    buttonframe = ctk.CTkFrame(master=homepage, width=200, height=645)
    buttonframe.place(x=0, y=0)

    mainframe = ctk.CTkFrame(master=homepage, border_width=2, width=882, height=560)
    mainframe.place(x=200, y=83)

    titleframe = ctk.CTkFrame(master=homepage, border_width=2, width=882, height=83)
    titleframe.place(x=200, y=0)
    
    admin_branch_label = ctk.CTkLabel(buttonframe, text='Admin Branch', font=('Helvetica', 20), width=180, height=30)
    admin_branch_label.place(x=10, y=25)

    button_options = {
        'font': ('Helvetica',20,'bold'),
        'width': 180,
        'height': 60,
        'border_color': "black",
        'border_width': 1
    }
    
    register_patient = ctk.CTkButton(buttonframe, text='Register patient', command=registerpatient, **button_options)
    register_patient.place(x=10, y=85)

    update_patient = ctk.CTkButton(buttonframe, text='Update patient', command=updatepatient, **button_options)
    update_patient.place(x=10, y=155)

    appointment_service = ctk.CTkButton(buttonframe, text='Appointment \nservice', command=appointmentservice, **button_options)
    appointment_service.place(x=10, y=225)

    add_doctor = ctk.CTkButton(buttonframe, text='Add Doctor', command=adddoctor, **button_options)
    add_doctor.place(x=10, y=295)

    delete_patient = ctk.CTkButton(buttonframe, text='Delete Patient', command=deletepatient, **button_options)
    delete_patient.place(x=10, y=365)

    delete_doctor = ctk.CTkButton(buttonframe, text='Delete Doctor', command=deletedoctor, **button_options)
    delete_doctor.place(x=10, y=435)

    title_label = ctk.CTkLabel(titleframe, text='Home Page', font=('Helvetica', 30,'bold'), width=880, height=83)
    title_label.place(x=10, y=1)

    welcome_label = ctk.CTkLabel(mainframe, text='Welcome', font=('Helvetica', 60,'bold'), width=880, height=60)
    welcome_label.place(x=10, y=60)

    cursor.execute(f"SELECT employeename FROM login WHERE username='{username}'")
    result = cursor.fetchone()
    name = result[0]
    user_label = ctk.CTkLabel(mainframe, text=name.capitalize(), font=('Helvetica', 43), width=880, height=43)
    user_label.place(x=10, y=150)

    homepage.mainloop()

def registerpatient():
    global patient_table
    global cursor
    global id_entry
    global name__entry
    global age_entry
    global gender_entry
    global bloodgroup_entry
    global phoneno_entry
    global email_entry
    global dataframe
    global entryframe

    mydb = mysql.connector.connect(host="localhost", user="root", password="92896868")
    cursor = mydb.cursor(buffered=True)
    cursor.execute("use hospital_management")

    for item in mainframe.winfo_children():
        item.destroy()
    for item in titleframe.winfo_children():
        item.destroy
        
    register_patient_title= ctk.CTkLabel(titleframe, text='Register Patient', font=('Helvetica', 30,'bold'), width=880, height=83)
    register_patient_title.place(x=10,y=1)

    dataframe = ctk.CTkFrame(master=mainframe, fg_color="black", border_color="white", border_width=1, width=878, height=360,corner_radius=1)
    dataframe.place(x=8, y=10)

    y_scroll = ttk.Scrollbar(master=dataframe, orient='vertical')
    x_scroll = ttk.Scrollbar(master=dataframe, orient='horizontal')

    columns = ("aadhar no", "name", "age", "gender", "blood group", "phone no", "email")
    patient_table = ttk.Treeview(dataframe, columns=columns, show="headings", yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set,height=15)

    patient_table.column("aadhar no", minwidth=120, width=160, anchor=ctk.CENTER)
    patient_table.column("name", minwidth=100, width=160, anchor=ctk.CENTER)
    patient_table.column("age", minwidth=30, width=100, anchor=ctk.CENTER)
    patient_table.column("gender", minwidth=50, width=130, anchor=ctk.CENTER)
    patient_table.column("blood group", minwidth=40, width=130, anchor=ctk.CENTER)
    patient_table.column("phone no", minwidth=100, width=150, anchor=ctk.CENTER)
    patient_table.column("email", minwidth=150, width=230, anchor=ctk.CENTER)

    patient_table.heading("aadhar no", text="Aadhar No.", anchor=ctk.CENTER)
    patient_table.heading("name", text="Name", anchor=ctk.CENTER)
    patient_table.heading("age", text="Age", anchor=ctk.CENTER)
    patient_table.heading("gender", text="Gender", anchor=ctk.CENTER)
    patient_table.heading("blood group", text="Blood Group", anchor=ctk.CENTER)
    patient_table.heading("phone no", text="Phone No.", anchor=ctk.CENTER)
    patient_table.heading("email", text="Email ID", anchor=ctk.CENTER)

    cursor.execute("SELECT * FROM patientdetails")
    for i in cursor:
        patient_table.insert("", "end", values=i)

    patient_table.grid(row=0,column=0)
    # patient_table.pack(fill=BOTH,expand=True)
    y_scroll.config(command=patient_table.yview)
    x_scroll.config(command=patient_table.xview)
    y_scroll.grid(row=0, column=1, sticky='ns')
    x_scroll.grid(row=1, column=0, sticky='ew')
    # y_scroll.pack(fill=Y,expand=True)
    # x_scroll.pack(fill=X,expand=True)

    dataframe.grid_rowconfigure(0, weight=1)
    dataframe.grid_columnconfigure(0, weight=1)

    entryframe = ctk.CTkFrame(master=mainframe,width=860, height=205,fg_color='transparent')
    entryframe.place(x=10, y=320)

    id_label = ctk.CTkLabel(entryframe, text="Aadhar No.",font=('Helvetica',14,'bold'))
    id_entry = ctk.CTkEntry(entryframe)
    name_label = ctk.CTkLabel(entryframe, text="Name",font=('Helvetica',14,'bold'))
    name__entry = ctk.CTkEntry(entryframe)
    age_label = ctk.CTkLabel(entryframe, text="Age",font=('Helvetica',14,'bold'))
    age_entry = ctk.CTkEntry(entryframe)
    gender_label = ctk.CTkLabel(entryframe, text="Gender",font=('Helvetica',14,'bold'))
    gender_entry = ctk.CTkEntry(entryframe)
    bloodgroup_label = ctk.CTkLabel(entryframe, text="Blood Group",font=('Helvetica',14,'bold'))
    bloodgroup_entry = ctk.CTkEntry(entryframe)
    phoneno_label = ctk.CTkLabel(entryframe, text="Phone No.",font=('Helvetica',14,'bold'))
    phoneno_entry = ctk.CTkEntry(entryframe)
    email_label = ctk.CTkLabel(entryframe, text="Email ID",font=('Helvetica',14,'bold'))
    email_entry = ctk.CTkEntry(entryframe)

    submit_button = ctk.CTkButton(entryframe, text="Submit", command=submit,font=('Helvetica',14,'bold'))

    id_label.place(relx=0.05, rely=0.1)
    id_entry.place(relx=0.2, rely=0.1)
    name_label.place(relx=0.05, rely=0.3)
    name__entry.place(relx=0.2, rely=0.3)
    age_label.place(relx=0.05, rely=0.5)
    age_entry.place(relx=0.2, rely=0.5)
    gender_label.place(relx=0.05, rely=0.7)
    gender_entry.place(relx=0.2, rely=0.7)

    bloodgroup_label.place(relx=0.5, rely=0.1)
    bloodgroup_entry.place(relx=0.65, rely=0.1)
    phoneno_label.place(relx=0.5, rely=0.3)
    phoneno_entry.place(relx=0.65, rely=0.3)
    email_label.place(relx=0.5, rely=0.5)
    email_entry.place(relx=0.65, rely=0.5)

    submit_button.place(relx=0.4, rely=0.85)

    mydb.commit()

def submit():
    global cursor
    mydb = mysql.connector.connect(host="localhost", user="root", password="92896868", database="hospital_management")
    cursor = mydb.cursor(buffered=True)
    cursor.execute("use hospital_management")

    idtemp = id_entry.get()
    nametemp = name__entry.get()
    agetemp = age_entry.get()
    genderchoice = gender_entry.get()
    bloodtemp = bloodgroup_entry.get()
    phonetemp = phoneno_entry.get()
    emailtemp = email_entry.get()

    id_entry.delete(0, END)
    name__entry.delete(0, END)
    age_entry.delete(0, END)
    gender_entry.delete(0, END)
    bloodgroup_entry.delete(0, END)
    phoneno_entry.delete(0, END)
    email_entry.delete(0, END)

    cursor.execute("insert into patientdetails values('"+str(idtemp)+"','"+nametemp+"','"+str(agetemp)+"','"+genderchoice+"','"+bloodtemp+"','"+str(phonetemp)+"','"+emailtemp+"')")

    for row in patient_table.get_children():
        patient_table.delete(row)

    cursor.execute("SELECT * FROM patientdetails")
    for row in cursor:
        aadhartemp, nametemp, agetemp, gendertemp, bloodtemp, phonetemp, emailtemp = row
        patient_table.insert("", "end", values=(aadhartemp, nametemp, agetemp, gendertemp, bloodtemp, phonetemp, emailtemp))

    mydb.commit()

def updatepatient():
    global cursor
    global update_patient_table
    global update_id_entry
    global update_name__entry
    global update_age_entry
    global update_gender_entry
    global update_bloodgroup_entry
    global update_phoneno_entry
    global update_email_entry

    mydb = mysql.connector.connect(host="localhost", user="root", password="92896868", database="hospital_management")
    cursor = mydb.cursor(buffered=True)
    cursor.execute("use hospital_management")

    for item in mainframe.winfo_children():
        item.destroy()
    for item in titleframe.winfo_children():
        item.destroy
        
    update_patient_title= ctk.CTkLabel(titleframe, text='Update Patient', font=('Helvetica', 30,'bold'), width=880, height=83)
    update_patient_title.place(x=10,y=1)

    update_dataframe = ctk.CTkFrame(master=mainframe, fg_color="black", border_color="white", border_width=1, width=878, height=360, corner_radius=1)
    update_dataframe.place(x=8, y=10)

    y_scroll = ttk.Scrollbar(update_dataframe, orient='vertical')
    x_scroll = ttk.Scrollbar(update_dataframe, orient='horizontal')

    columns = ("aadhar no", "name", "age", "gender", "blood group", "phone no", "email")
    update_patient_table = ttk.Treeview(update_dataframe, columns=columns, show="headings", yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set, height=15)

    update_patient_table.column("aadhar no", minwidth=120, width=160, anchor=ctk.CENTER)
    update_patient_table.column("name", minwidth=100, width=160, anchor=ctk.CENTER)
    update_patient_table.column("age", minwidth=30, width=100, anchor=ctk.CENTER)
    update_patient_table.column("gender", minwidth=50, width=130, anchor=ctk.CENTER)
    update_patient_table.column("blood group", minwidth=40, width=130, anchor=ctk.CENTER)
    update_patient_table.column("phone no", minwidth=100, width=150, anchor=ctk.CENTER)
    update_patient_table.column("email", minwidth=150, width=230, anchor=ctk.CENTER)

    update_patient_table.heading("aadhar no", text="Aadhar No.", anchor=ctk.CENTER)
    update_patient_table.heading("name", text="Name", anchor=ctk.CENTER)
    update_patient_table.heading("age", text="Age", anchor=ctk.CENTER)
    update_patient_table.heading("gender", text="Gender", anchor=ctk.CENTER)
    update_patient_table.heading("blood group", text="Blood Group", anchor=ctk.CENTER)
    update_patient_table.heading("phone no", text="Phone No.", anchor=ctk.CENTER)
    update_patient_table.heading("email", text="Email ID", anchor=ctk.CENTER)

    cursor.execute("SELECT * FROM patientdetails")
    a = 0
    for i in cursor:
        aadhartemp, nametemp, agetemp, gendertemp, bloodtemp, phonetemp, emailtemp = i
        update_patient_table.insert("", a, text="", values=(aadhartemp, nametemp, agetemp, gendertemp, bloodtemp, phonetemp, emailtemp))
        a += 1

    update_patient_table.grid(row=0,column=0)
    y_scroll.config(command=update_patient_table.yview)
    x_scroll.config(command=update_patient_table.xview)
    y_scroll.grid(row=0, column=1, sticky='ns')
    x_scroll.grid(row=1, column=0, sticky='ew')

    update_entryframe = ctk.CTkFrame(master=mainframe,width=860, height=205,fg_color='transparent')
    update_entryframe.place(x=10, y=320)

    update_id_label = ctk.CTkLabel(update_entryframe, text="Aadhar No.",font=('Helvetica',14,'bold'))
    update_id_entry = ctk.CTkEntry(update_entryframe)
    update_name_label = ctk.CTkLabel(update_entryframe, text="Name",font=('Helvetica',14,'bold'))
    update_name__entry = ctk.CTkEntry(update_entryframe)
    update_age_label = ctk.CTkLabel(update_entryframe, text="Age",font=('Helvetica',14,'bold'))
    update_age_entry = ctk.CTkEntry(update_entryframe)
    update_gender_label = ctk.CTkLabel(update_entryframe, text="Gender",font=('Helvetica',14,'bold'))
    update_gender_entry = ctk.CTkEntry(update_entryframe)
    update_bloodgroup_label = ctk.CTkLabel(update_entryframe, text="Blood Group",font=('Helvetica',14,'bold'))
    update_bloodgroup_entry = ctk.CTkEntry(update_entryframe)
    update_phoneno_label = ctk.CTkLabel(update_entryframe, text="Phone No.",font=('Helvetica',14,'bold'))
    update_phoneno_entry = ctk.CTkEntry(update_entryframe)
    update_email_label = ctk.CTkLabel(update_entryframe, text="Email ID",font=('Helvetica',14,'bold'))
    update_email_entry = ctk.CTkEntry(update_entryframe)
    
    update_submit_button = ctk.CTkButton(update_entryframe, text="Submit", command=submit,font=('Helvetica',14,'bold'))

    update_id_label.place(relx=0.05, rely=0.1)
    update_id_entry.place(relx=0.2, rely=0.1)
    update_name_label.place(relx=0.05, rely=0.3)
    update_name__entry.place(relx=0.2, rely=0.3)
    update_age_label.place(relx=0.05, rely=0.5)
    update_age_entry.place(relx=0.2, rely=0.5)
    update_gender_label.place(relx=0.05, rely=0.7)
    update_gender_entry.place(relx=0.2, rely=0.7)
    update_bloodgroup_label.place(relx=0.5, rely=0.1)
    update_bloodgroup_entry.place(relx=0.65, rely=0.1)
    update_phoneno_label.place(relx=0.5, rely=0.3)
    update_phoneno_entry.place(relx=0.65, rely=0.3)
    update_email_label.place(relx=0.5, rely=0.5)
    update_email_entry.place(relx=0.65, rely=0.5)

    update_submit_button.place(relx=0.4, rely=0.85)

    mydb.commit()


def update():
    global cursor
    mydb = mysql.connector.connect(host="localhost", user="root", password="92896868", database="hospital_management")
    cursor = mydb.cursor(buffered=True)
    cursor.execute("use hospital_management")

    idtemp = update_id_entry.get()
    nametemp = update_name__entry.get()
    agetemp = update_age_entry.get()
    genderchoice = update_gender_entry.get()
    bloodtemp = update_bloodgroup_entry.get()
    phonetemp = update_phoneno_entry.get()
    emailtemp = update_email_entry.get()

    update_id_entry.delete(0, END)
    update_name__entry.delete(0, END)
    update_age_entry.delete(0, END)
    update_gender_entry.delete(0, END)
    update_bloodgroup_entry.delete(0, END)
    update_phoneno_entry.delete(0, END)
    update_email_entry.delete(0, END)    

    cursor.execute(f"UPDATE patientdetails SET name='{nametemp}', age='{agetemp}', gender='{genderchoice}', bloodgroup='{bloodtemp}', phoneno='{phonetemp}', email='{emailtemp}' WHERE aadharno='{idtemp}'")
    for row in update_patient_table.get_children():
        update_patient_table.delete(row)

    cursor.execute("SELECT * FROM patientdetails")
    for row in cursor:
        aadhartemp, nametemp, agetemp, gendertemp, bloodtemp, phonetemp, emailtemp = row
        update_patient_table.insert("", "end", values=(aadhartemp, nametemp, agetemp, gendertemp, bloodtemp, phonetemp, emailtemp))
    mydb.commit()

def appointmentservice():
    global cursor
    global app_aadhar_entry 
    global app_doc_entry
    global doc_speci_entry
    global app_doc_dataframe
    global app_entryframe
    
    mydb = mysql.connector.connect(host="localhost", user="root", password="92896868", database="hospital_management")
    cursor = mydb.cursor(buffered=True)
    cursor.execute("use hospital_management")

    for item in mainframe.winfo_children():
        item.destroy()

    app_doc_dataframe = ctk.CTkFrame(master=mainframe,border_width=1, width=860, height=360)
    app_doc_dataframe.place(x=8, y=10)

    y_scroll = ttk.Scrollbar(app_doc_dataframe, orient=VERTICAL)
    x_scroll = ttk.Scrollbar(app_doc_dataframe, orient=HORIZONTAL)

    app_doc_table = ttk.Treeview(app_doc_dataframe, columns=("empid", "name", "age", "gender", "speci", "phone no", "email"),
                                yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set, height=15)
    app_doc_table["show"] = "headings"

    app_doc_table.column("empid", minwidth=120, width=160, anchor=ctk.CENTER)
    app_doc_table.column("name", minwidth=100, width=160, anchor=ctk.CENTER)
    app_doc_table.column("age", minwidth=30, width=100, anchor=ctk.CENTER)
    app_doc_table.column("gender", minwidth=50, width=130, anchor=ctk.CENTER)
    app_doc_table.column("speci", minwidth=40, width=130, anchor=ctk.CENTER)
    app_doc_table.column("phone no", minwidth=100, width=150, anchor=ctk.CENTER)
    app_doc_table.column("email", minwidth=150, width=230, anchor=ctk.CENTER)

    app_doc_table.heading("empid", text="Employee ID", anchor=ctk.CENTER)
    app_doc_table.heading("name", text="Name", anchor=ctk.CENTER)
    app_doc_table.heading("age", text="Age", anchor=ctk.CENTER)
    app_doc_table.heading("gender", text="Gender", anchor=ctk.CENTER)
    app_doc_table.heading("speci", text="Specialization", anchor=ctk.CENTER)
    app_doc_table.heading("phone no", text="Phone No.", anchor=ctk.CENTER)
    app_doc_table.heading("email", text="Email ID", anchor=ctk.CENTER)

    cursor.execute("SELECT * FROM doctordetails")
    a = 0
    for i in cursor:
        empidtemp, nametemp, agetemp, gendertemp, specitemp, phonetemp, emailtemp = i
        app_doc_table.insert("", a, text="", values=(empidtemp, nametemp, agetemp, gendertemp, specitemp, phonetemp, emailtemp))
        a += 1

    app_doc_table.grid(row=0, column=0)

    y_scroll.config(command=app_doc_table.yview)
    x_scroll.config(command=app_doc_table.xview)
    y_scroll.grid(row=0, column=1, sticky='ns')
    x_scroll.grid(row=1, column=0, sticky='ew')

    app_doc_dataframe.grid_rowconfigure(0, weight=1)
    app_doc_dataframe.grid_columnconfigure(0, weight=1)

    app_entryframe = ctk.CTkFrame(master=mainframe,width=860, height=205, fg_color='transparent')
    app_entryframe.place(x=10, y=300)

    app_aadhar_label = ctk.CTkLabel(master=app_entryframe, text="Aadhar No", font=('Helvetica', 14, 'bold'))
    app_aadhar_entry = ctk.CTkEntry(master=app_entryframe)

    app_doc_label = ctk.CTkLabel(master=app_entryframe, text="Doctor Name", font=('Helvetica', 14, 'bold'))
    app_doc_entry = ctk.CTkEntry(master=app_entryframe)

    doc_speci_label = ctk.CTkLabel(master=app_entryframe, text="Specialization", font=('Helvetica', 14, 'bold'))
    doc_speci_entry = ctk.CTkEntry(master=app_entryframe)

    print_invoice = ctk.CTkButton(master=app_entryframe, text="Print Invoice", command=printinvoice, font=('Helvetica', 14, 'bold'))

    app_aadhar_label.place(relx=0.1, rely=0.35, anchor="w")
    app_aadhar_entry.place(relx=0.19, rely=0.35, anchor="w")

    app_doc_label.place(relx=0.6, rely=0.35, anchor="w")
    app_doc_entry.place(relx=0.71, rely=0.35, anchor="w")

    doc_speci_label.place(relx=0.35, rely=0.52, anchor="w")
    doc_speci_entry.place(relx=0.47, rely=0.52, anchor="w")

    print_invoice.place(relx=0.43, rely=0.75, anchor="w")

    mydb.commit()

def printinvoice():
    import jinja2
    import pdfkit
    import datetime
    import random
    import os
    import win32api

    global cursor
    mydb = mysql.connector.connect(host="localhost", user="root", password="92896868", database="hospital_management")
    cursor = mydb.cursor(buffered=True)
    cursor.execute("use hospital_management")

    aadhar=app_aadhar_entry.get()
    doc_name=app_doc_entry.get()
    speci=doc_speci_entry.get()

    cursor.execute(f"SELECT * FROM patientdetails WHERE aadharno='{aadhar}'")
    result = cursor.fetchone()

    if result:
        idtemp, name, age, gender, blood_g, phone_n, email_id = result
    else:
        print('moonji')

    a = random.randint(1, 12)
    b = random.randint(1, 11) * 5
    time=f'{a}:{b}'
    curr_time=datetime.datetime.now()
    dic = {
        'name':name,
        'gender':gender,
        'phone_n':phone_n,
        'curr_time':curr_time,
        'age':age,
        'blood_g':blood_g,
        'email_id':email_id,
        'curr_user':username,
        'doc_name':doc_name,
        'speci':speci,
        'time':time
    }

    pdf_no=random.randint(0,100000)
    pdfname=f'pdf_generated{pdf_no}'
    pdflocation=fr"C:\Users\moham\OneDrive\Desktop\cs project\{pdfname}.pdf"
    template_dir = os.path.abspath(r"C:\Users\moham\OneDrive\Desktop\cs project")

    templete_loader = jinja2.FileSystemLoader(template_dir)
    templete_env = jinja2.Environment(loader=templete_loader)
    templete=templete_env.get_template('project.html')
    output_text=templete.render(dic)

    config = pdfkit.configuration(wkhtmltopdf=r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe")
    pdfkit.from_string(output_text,fr"C:\Users\moham\OneDrive\Desktop\cs project\{pdfname}.pdf",configuration=config)
    # os.startfile(f'{pdflocation}','print')
    pdfpath=fr"C:\Users\moham\OneDrive\Desktop\cs project\{pdfname}.pdf"
    win32api.ShellExecute(0,'print',pdfpath,None,'.',0)
    # messagebox.showinfo(title='Printing',message='Printing in progress')
    

def adddoctor():
    global doc_table
    global cursor
    global empid_entry
    global docname_entry
    global docage_entry
    global docgender_entry
    global speciality_entry
    global docphoneno_entry
    global docemail_entry
    global doc_dataframe
    global doc_entryframe

    mydb = mysql.connector.connect(host="localhost", user="root", password="92896868", database="hospital_management")
    cursor = mydb.cursor(buffered=True)
    

    for item in mainframe.winfo_children():
        item.destroy()
    for item in titleframe.winfo_children():
        item.destroy
        
    add_doc_title= ctk.CTkLabel(titleframe, text='Add Doctor', font=('Helvetica', 30,'bold'), width=880, height=83)
    add_doc_title.place(x=10,y=1)

    doc_dataframe = ctk.CTkFrame(master=mainframe, fg_color="black", border_color="white", border_width=1, width=878, height=360, corner_radius=1)
    doc_dataframe.place(x=8, y=10)

    y_scroll = ttk.Scrollbar(doc_dataframe, orient=VERTICAL)
    x_scroll = ttk.Scrollbar(doc_dataframe, orient=HORIZONTAL)

    doc_table = ttk.Treeview(doc_dataframe, columns=("empid", "name", "age", "gender", "speci", "phone no", "email"),yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set, height=15)
    doc_table["show"] = "headings"
    
    doc_table.column("empid", minwidth=120, width=160, anchor=ctk.CENTER)
    doc_table.column("name", minwidth=100, width=160, anchor=ctk.CENTER)
    doc_table.column("age", minwidth=30, width=100, anchor=ctk.CENTER)
    doc_table.column("gender", minwidth=50, width=130, anchor=ctk.CENTER)
    doc_table.column("speci", minwidth=40, width=130, anchor=ctk.CENTER)
    doc_table.column("phone no", minwidth=100, width=150, anchor=ctk.CENTER)
    doc_table.column("email", minwidth=150, width=230, anchor=ctk.CENTER)

    doc_table.heading("empid", text="Employee ID", anchor=ctk.CENTER)
    doc_table.heading("name", text="Name", anchor=ctk.CENTER)
    doc_table.heading("age", text="Age", anchor=ctk.CENTER)
    doc_table.heading("gender", text="Gender", anchor=ctk.CENTER)
    doc_table.heading("speci", text="Specialization", anchor=ctk.CENTER)
    doc_table.heading("phone no", text="Phone No.", anchor=ctk.CENTER)
    doc_table.heading("email", text="Email ID", anchor=ctk.CENTER)

    cursor.execute("SELECT * FROM doctordetails")
    for i in cursor:
        doc_table.insert("", "end", values=i)

    doc_table.grid(row=0,column=0)
    y_scroll.config(command=doc_table.yview)
    x_scroll.config(command=doc_table.xview)
    y_scroll.grid(row=0, column=1, sticky='ns')
    x_scroll.grid(row=1, column=0, sticky='ew')

    doc_dataframe.grid_rowconfigure(0, weight=1)
    doc_dataframe.grid_columnconfigure(0, weight=1)

    doc_entryframe = ctk.CTkFrame(master=mainframe, width=860, height=205, fg_color='transparent')
    doc_entryframe.place(x=10, y=320)

    empid_label = ctk.CTkLabel(master=doc_entryframe, text="Employee ID", font=('Helvetica', 14, 'bold'))
    empid_entry = ctk.CTkEntry(master=doc_entryframe)
    docname_label = ctk.CTkLabel(master=doc_entryframe, text="Name", font=('Helvetica', 14, 'bold'))
    docname_entry = ctk.CTkEntry(master=doc_entryframe)
    docage_label = ctk.CTkLabel(master=doc_entryframe, text="Age", font=('Helvetica', 14, 'bold'))
    docage_entry = ctk.CTkEntry(master=doc_entryframe)
    docgender_label = ctk.CTkLabel(master=doc_entryframe, text="Gender", font=('Helvetica', 14, 'bold'))
    docgender_entry = ctk.CTkEntry(master=doc_entryframe)
    speciality_label = ctk.CTkLabel(master=doc_entryframe, text="Specialization", font=('Helvetica', 14, 'bold'))
    speciality_entry = ctk.CTkEntry(master=doc_entryframe)
    docphoneno_label = ctk.CTkLabel(master=doc_entryframe, text="Phone No.", font=('Helvetica', 14, 'bold'))
    docphoneno_entry = ctk.CTkEntry(master=doc_entryframe)
    docemail_label = ctk.CTkLabel(master=doc_entryframe, text="Email ID", font=('Helvetica', 14, 'bold'))
    docemail_entry = ctk.CTkEntry(master=doc_entryframe)

    submit_button = ctk.CTkButton(master=doc_entryframe, text="Submit", command=docsubmit, font=('Helvetica', 14, 'bold'))

    empid_label.place(relx=0.05, rely=0.1)
    empid_entry.place(relx=0.2, rely=0.1)
    docname_label.place(relx=0.05, rely=0.3)
    docname_entry.place(relx=0.2, rely=0.3)
    docage_label.place(relx=0.05, rely=0.5)
    docage_entry.place(relx=0.2, rely=0.5)
    docgender_label.place(relx=0.05, rely=0.7)
    docgender_entry.place(relx=0.2, rely=0.7)

    speciality_label.place(relx=0.5, rely=0.1)
    speciality_entry.place(relx=0.65, rely=0.1)
    docphoneno_label.place(relx=0.5, rely=0.3)
    docphoneno_entry.place(relx=0.65, rely=0.3)
    docemail_label.place(relx=0.5, rely=0.5)
    docemail_entry.place(relx=0.65, rely=0.5)

    submit_button.place(relx=0.4, rely=0.85)

    mydb.commit()



def docsubmit():
    global cursor
    mydb = mysql.connector.connect(host="localhost", user="root", password="92896868", database="hospital_management")
    cursor = mydb.cursor(buffered=True)
    cursor.execute("use hospital_management")

    docidtemp = empid_entry.get()
    docnametemp = docname_entry.get()
    docagetemp = docage_entry.get()
    docgendertemp = docgender_entry.get()
    docspecitemp = speciality_entry.get()
    docphonetemp = docphoneno_entry.get()
    docemailtemp = docemail_entry.get()

    empid_entry.delete(0, END)
    docname_entry.delete(0, END)
    docage_entry.delete(0, END)
    docgender_entry.delete(0, END)
    speciality_entry.delete(0, END)
    docphoneno_entry.delete(0, END)
    docemail_entry.delete(0, END)

    cursor.execute("insert into doctordetails values('"+str(docidtemp)+"','"+docnametemp+"','"+str(docagetemp)+"','"+docgendertemp+"','"+docspecitemp+"','"+str(docphonetemp)+"','"+docemailtemp+"')")

    for row in doc_table.get_children():
        doc_table.delete(row)

    cursor.execute("SELECT * FROM doctordetails")
    for row in cursor:
        aadhartemp, nametemp, agetemp, gendertemp, specitemp, phonetemp, emailtemp = row
        doc_table.insert("", "end", values=(aadhartemp, nametemp, agetemp, gendertemp, specitemp, phonetemp, emailtemp))
    mydb.commit()
    
def deletepatient():
    global delpatient_table
    global delpatient_id_entry

    mydb = mysql.connector.connect(host="localhost", user="root", password="92896868", database="hospital_management")
    cursor = mydb.cursor(buffered=True)

    for item in mainframe.winfo_children():
        item.destroy()
    for item in titleframe.winfo_children():
        item.destroy
        
    del_patient_title= ctk.CTkLabel(titleframe, text='Delete Patient', font=('Helvetica', 30,'bold'), width=880, height=83)
    del_patient_title.place(x=10,y=1)

    delpatient_dataframe = ctk.CTkFrame(master=mainframe, fg_color="black", border_color="white", border_width=1, width=878, height=360, corner_radius=1)
    delpatient_dataframe.place(x=8, y=10)

    y_scroll = ttk.Scrollbar(delpatient_dataframe, orient=VERTICAL)
    x_scroll = ttk.Scrollbar(delpatient_dataframe, orient=HORIZONTAL)

    delpatient_table = ttk.Treeview(delpatient_dataframe, columns=("empid", "name", "age", "gender", "blood group", "phone no", "email"),
                                    yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set, height=15)
    delpatient_table["show"] = "headings"

    delpatient_table.column("empid", minwidth=120, width=160, anchor=ctk.CENTER)
    delpatient_table.column("name", minwidth=100, width=160, anchor=ctk.CENTER)
    delpatient_table.column("age", minwidth=30, width=100, anchor=ctk.CENTER)
    delpatient_table.column("gender", minwidth=50, width=130, anchor=ctk.CENTER)
    delpatient_table.column("blood group", minwidth=40, width=130, anchor=ctk.CENTER)
    delpatient_table.column("phone no", minwidth=100, width=150, anchor=ctk.CENTER)
    delpatient_table.column("email", minwidth=150, width=230, anchor=ctk.CENTER)

    delpatient_table.heading("empid", text="Aadhar No.", anchor=ctk.CENTER)
    delpatient_table.heading("name", text="Name", anchor=ctk.CENTER)
    delpatient_table.heading("age", text="Age", anchor=ctk.CENTER)
    delpatient_table.heading("gender", text="Gender", anchor=ctk.CENTER)
    delpatient_table.heading("blood group", text="Blood Group", anchor=ctk.CENTER)
    delpatient_table.heading("phone no", text="Phone No.", anchor=ctk.CENTER)
    delpatient_table.heading("email", text="Email ID", anchor=ctk.CENTER)

    cursor.execute("SELECT * FROM patientdetails")
    a = 0
    for i in cursor:
        aadhartemp, nametemp, agetemp, gendertemp, bloodtemp, phonetemp, emailtemp = i
        delpatient_table.insert("", a, text="", values=(aadhartemp, nametemp, agetemp, gendertemp, bloodtemp, phonetemp, emailtemp))
        a += 1

    delpatient_table.grid(row=0, column=0)

    y_scroll.config(command=delpatient_table.yview)
    x_scroll.config(command=delpatient_table.xview)
    y_scroll.grid(row=0, column=1, sticky='ns')
    x_scroll.grid(row=1, column=0, sticky='ew')

    delpatient_dataframe.grid_rowconfigure(0, weight=1)
    delpatient_dataframe.grid_columnconfigure(0, weight=1)

    delpatient_entryframe = ctk.CTkFrame(master=mainframe, width=860, height=205, fg_color='transparent')
    delpatient_entryframe.place(x=10, y=320)

    delpatient_id_label = ctk.CTkLabel(master=delpatient_entryframe, text="Enter Aadhar No", font=('Helvetica', 14, 'bold'))
    delpatient_id_entry = ctk.CTkEntry(master=delpatient_entryframe)
    delpatient_delete_button = ctk.CTkButton(master=delpatient_entryframe, text="Delete", command=patientdelete, font=('Helvetica', 14, 'bold'))

    delpatient_id_label.place(relx=0.3, rely=0.3)
    delpatient_id_entry.place(relx=0.45, rely=0.3)
    delpatient_delete_button.place(relx=0.4, rely=0.6)

    mydb.commit()

def patientdelete():
    global cursor
    mydb=mysql.connector.connect(host="localhost",user="root",password="92896868")
    cursor=mydb.cursor(buffered=True)
    cursor.execute("use hospital_management")
    patientidtemp=delpatient_id_entry.get()
    delpatient_id_entry.delete(0,END)
    cursor.execute(f"delete from patientdetails where aadharno='{patientidtemp}'")
    for row in delpatient_table.get_children():
        delpatient_table.delete(row)

    cursor.execute("SELECT * FROM patientdetails")
    for row in cursor:
        aadhartemp, nametemp, agetemp, gendertemp, bloodtemp, phonetemp, emailtemp = row
        delpatient_table.insert("", "end", values=(aadhartemp, nametemp, agetemp, gendertemp, bloodtemp, phonetemp, emailtemp))
    mydb.commit()

def deletedoctor():
    global deldoc_table
    global deldoc_id_entry

    mydb = mysql.connector.connect(host="localhost", user="root", password="92896868", database="hospital_management")
    cursor = mydb.cursor(buffered=True)

    for item in mainframe.winfo_children():
        item.destroy()
    for item in titleframe.winfo_children():
        item.destroy
        
    del_doc_title= ctk.CTkLabel(titleframe, text='Delete Doctor', font=('Helvetica', 30,'bold'), width=880, height=83)
    del_doc_title.place(x=10,y=1)

    deldoc_dataframe = ctk.CTkFrame(master=mainframe, fg_color="black", border_color="white", border_width=1, width=878, height=360, corner_radius=1)
    deldoc_dataframe.place(x=8, y=10)

    y_scroll = ttk.Scrollbar(deldoc_dataframe, orient=VERTICAL)
    x_scroll = ttk.Scrollbar(deldoc_dataframe, orient=HORIZONTAL)

    deldoc_table = ttk.Treeview(deldoc_dataframe, columns=("empid", "name", "age", "gender", "speci", "phone no", "email"),
                                yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set, height=15)
    deldoc_table["show"] = "headings"

    deldoc_table.column("empid", minwidth=120, width=160, anchor=ctk.CENTER)
    deldoc_table.column("name", minwidth=100, width=160, anchor=ctk.CENTER)
    deldoc_table.column("age", minwidth=30, width=100, anchor=ctk.CENTER)
    deldoc_table.column("gender", minwidth=50, width=130, anchor=ctk.CENTER)
    deldoc_table.column("speci", minwidth=40, width=130, anchor=ctk.CENTER)
    deldoc_table.column("phone no", minwidth=100, width=150, anchor=ctk.CENTER)
    deldoc_table.column("email", minwidth=150, width=230, anchor=ctk.CENTER)

    deldoc_table.heading("empid", text="Employee ID", anchor=ctk.CENTER)
    deldoc_table.heading("name", text="Name", anchor=ctk.CENTER)
    deldoc_table.heading("age", text="Age", anchor=ctk.CENTER)
    deldoc_table.heading("gender", text="Gender", anchor=ctk.CENTER)
    deldoc_table.heading("speci", text="Specialization", anchor=ctk.CENTER)
    deldoc_table.heading("phone no", text="Phone No.", anchor=ctk.CENTER)
    deldoc_table.heading("email", text="Email ID", anchor=ctk.CENTER)

    cursor.execute("SELECT * FROM doctordetails")
    a = 0
    for i in cursor:
        empidtemp, nametemp, agetemp, gendertemp, specitemp, phonetemp, emailtemp = i
        deldoc_table.insert("", a, text="", values=(empidtemp, nametemp, agetemp, gendertemp, specitemp, phonetemp, emailtemp))
        a += 1

    deldoc_table.grid(row=0, column=0)

    y_scroll.config(command=deldoc_table.yview)
    x_scroll.config(command=deldoc_table.xview)
    y_scroll.grid(row=0, column=1, sticky='ns')
    x_scroll.grid(row=1, column=0, sticky='ew')

    deldoc_dataframe.grid_rowconfigure(0, weight=1)
    deldoc_dataframe.grid_columnconfigure(0, weight=1)

    deldoc_entryframe = ctk.CTkFrame(master=mainframe, width=860, height=205, fg_color='transparent')
    deldoc_entryframe.place(x=10, y=320)

    deldoc_id_label = ctk.CTkLabel(master=deldoc_entryframe, text="Enter Employee ID:", font=('Helvetica', 14, 'bold'))
    deldoc_id_entry = ctk.CTkEntry(master=deldoc_entryframe)
    deldoc_delete_button = ctk.CTkButton(master=deldoc_entryframe, text="Delete", command=docdelete, font=('Helvetica', 14, 'bold'))

    deldoc_id_label.place(relx=0.35, rely=0.3)
    deldoc_id_entry.place(relx=0.52, rely=0.3)
    deldoc_delete_button.place(relx=0.43, rely=0.59)

    mydb.commit()

def docdelete():
    mydb = mysql.connector.connect(host="localhost", user="root", password="92896868", database="hospital_management")
    cursor = mydb.cursor(buffered=True)
    
    docidtemp = deldoc_id_entry.get()
    deldoc_id_entry.delete(0, END)
    
    cursor.execute(f"DELETE FROM doctordetails WHERE empid='{docidtemp}'")
    
    for row in deldoc_table.get_children():
        deldoc_table.delete(row)

    cursor.execute("SELECT * FROM doctordetails")
    for row in cursor:
        empidtemp, nametemp, agetemp, gendertemp, specitemp, phonetemp, emailtemp = row
        deldoc_table.insert("", "end", values=(empidtemp, nametemp, agetemp, gendertemp, specitemp, phonetemp, emailtemp))
    
    mydb.commit()

loginwindow = ctk.CTkFrame(master=root,fg_color='transparent')
loginwindow.pack()

login_label = ctk.CTkLabel(master=loginwindow, text='Login', font=("Helvetica", 24,'bold'))
username_label = ctk.CTkLabel(master=loginwindow, text='Username', font=("Helvetica", 14,'bold'))
username_entry = ctk.CTkEntry(master=loginwindow, width=200,placeholder_text='Enter your username')
password_label = ctk.CTkLabel(master=loginwindow, text='Password', font=("Helvetica", 14,'bold'))
password_entry = ctk.CTkEntry(master=loginwindow, show="*", width=200,placeholder_text='Enter your password')

login_button = ctk.CTkButton(master=loginwindow, text='Login', command=login,font=("Helvetica", 14,'bold'))
signup_button = ctk.CTkButton(master=loginwindow, text='Create Account', command=signup,font=("Helvetica", 14,'bold'))

login_label.grid(row=0, column=0, columnspan=2, pady=10)
username_label.grid(row=1, column=0, padx=10,pady=2, sticky='w')
username_entry.grid(row=2, column=0, padx=10,pady=2, sticky='w')
password_label.grid(row=3, column=0, padx=10,pady=2, sticky='w')
password_entry.grid(row=4, column=0, padx=10,pady=2, sticky='w')
login_button.grid(row=6, column=0, columnspan=2, pady=10)
signup_button.grid(row=7, column=0, columnspan=2, pady=5)
root.mainloop()