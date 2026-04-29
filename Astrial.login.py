import customtkinter as ctk
import tkinter as tk
import threading
from datetime import datetime


Master_credentials = {"Eugeneagyepong":{"password":"Pesamfile1","name":"Eugene Agyepong"},"admin":{"name":"admin","password":"admin"}}

class Layout(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Astrial Projection")
        self.geometry("1260x800")
        ctk.set_appearance_mode("light")
        self.configure(fg_color=("#F0FDFA","#0A1628"))

        self.large_font = ctk.CTkFont(family="Roboto",size=60)
        self.title_font = ctk.CTkFont(family="Roboto",size=40)
        self.normal_font = ctk.CTkFont(family="Roboto",size=25)
        self.small_font = ctk.CTkFont(family="Roboto",size=13)
        self.login()


    # login widgets    
    def login(self):
        self.widgets_clear_sign_in_and_sign_app()
        self.grid_columnconfigure(0,weight=6)
        self.grid_columnconfigure(1,weight=4)
        self.grid_rowconfigure(0,weight=1)

        
        self.configure(fg_color=("#F0FDFA","#0A1628"))
        self.login_left_frame = ctk.CTkFrame(self,corner_radius=0,fg_color=("#F0FDFA","#0A1628"))
        self.login_left_frame.grid(row=0,column=0,pady=5,padx=5,sticky="nsew")
        self.login_right_frame = ctk.CTkFrame(self,corner_radius=20,fg_color=("#00C2FF","#0D3358"))
        self.login_right_frame.grid(row=0,column=1,pady=5,padx=5,sticky="nsew")

        # create a login box 1 row 1 column
        self.login_left_frame.grid_columnconfigure(0,weight=1)
        self.login_left_frame.grid_rowconfigure(0,weight=1)

        

        # create a login box frame
        self.login_box = ctk.CTkFrame(self.login_left_frame,corner_radius=30,fg_color=("#FFFFFF","#0F2137"))
        self.login_box.grid(row=2,column=0,padx=100,pady=100)

        

        # Create the widgets in the login widgets
       
        self.login_title_label = ctk.CTkLabel(self.login_box,text="Sign in",font=self.title_font)
        self.login_title_label.grid(row=1,column=0,padx=30,pady=30,sticky="we")
        
        self.username_label = ctk.CTkLabel(self.login_box,text="Username",font=self.normal_font)
        self.username_label.grid(row=2,column=0,padx=20,pady=20)
        self.username_entry = ctk.CTkEntry(self.login_box,height=4,font=self.normal_font,width=300,corner_radius=5)
        self.username_entry.grid(row=2,column=1,padx=20,pady=20)        
        
        self.password_label = ctk.CTkLabel(self.login_box,text="Password",font=self.normal_font)
        self.password_label.grid(row=3,column=0,padx=20,pady=20)
        self.password_entry = ctk.CTkEntry(self.login_box,height=4,font=self.normal_font,width=300)
        self.password_entry.grid(row=3,column=1,padx=20,pady=20)

        self.checkstate =tk.IntVar()
        self.checkbox = ctk.CTkCheckBox(self.login_box,text="Remember me",variable=self.checkstate)
        self.checkbox.grid(row=4,column=0)
        

        self.sign_in_btn = ctk.CTkButton(self.login_box,text="Sign in",fg_color="#00C2FF",width=300,corner_radius=25,hover_color="#004C4C",command=self.login_threading,text_color=("white","black"))
        self.sign_in_btn.grid(row=5,column=1,sticky="we",padx=20,pady=20)

        # sign in to Astrial Projection
        self.login_title_label = ctk.CTkLabel(self.login_left_frame,text="🗿 Sign in to Astral Projection",font=self.large_font,text_color=("#00C2FF","white"))
        self.login_title_label.grid(row=1,column=0,sticky="nsew",padx=10,pady=10)





        
        
        



        # RIGHT SIDE HELLO FRIEND frame box
        self.login_right_frame.grid_rowconfigure(0,weight=1)
        self.right_box_frame =ctk.CTkFrame(self.login_right_frame,fg_color="transparent")
        self.right_box_frame.grid(row=0,column=0)


        # Hello friend label sign up
        self.hello_comrade = ctk.CTkLabel(self.right_box_frame,text="Hello, Comrade!",font=self.large_font,text_color="white")
        self.hello_comrade.grid(row=0,column=0,padx=20,pady=20)

        self.ready_comrade = ctk.CTkLabel(self.right_box_frame,text="Ready to become part of the comrade family?",font=self.small_font,text_color=("white","#38BDF8"))
        self.ready_comrade.grid(row=1,column=0,padx=20,pady=20)

        self.comrade_btn_sign_up =ctk.CTkButton(self.right_box_frame,text="Join us",font=self.small_font,corner_radius=25,fg_color="white",text_color=("#00C2FF","black"),hover_color="#004C4C",command=self.sign_up)
        self.comrade_btn_sign_up.grid(row=2,column=0,padx=10,pady=10)

         # Light mode and dark mode
        self.dark_title_btn = ctk.CTkButton(self.login_left_frame,text="🌙",font=self.normal_font,text_color=("gray10","white"),fg_color="transparent",hover_color=("#F0FDFA","#0A1628"),command=self.first_dark_state)
        self.dark_title_btn.grid(row=0,column=0)




    
       

    def first_dark_state(self):
        self.current_mode = ctk.get_appearance_mode()
        if self.current_mode == "Light":
            ctk.set_appearance_mode("dark")
            self.dark_title_btn.configure(text="☀")
        else:
            ctk.set_appearance_mode("light")
            self.dark_title_btn.configure(text="🌙")


    
            

    
        
        

    
        

    
    

    def login_threading(self):
        self.sign_in_btn.configure(state="disabled",text="Signing in....")
        threading.Thread(target=self.login_logic,daemon=True).start()
        

    def login_logic(self):
        global Master_credentials
        self.stored_username_login = self.username_entry.get()
        self.stored_password_login = self.password_entry.get()
        self.remember_me = self.checkstate.get()

        

        if self.stored_username_login in Master_credentials:
            if Master_credentials[self.stored_username_login]['password'] == self.stored_password_login:
                if self.remember_me == 1:
                    Master_credentials[self.stored_username_login]['remember_me'] = True
                    app.after(0,self.main_window)
                else:
                    
                    app.after(0,self.main_window)
                    
            else:
                app.after(0,lambda:self.password_entry.delete(0,ctk.END))
                app.after(0,lambda:self.password_entry.configure(placeholder_text="Incorrect password",placeholder_text_color="red"))
                app.after(0,lambda:self.sign_in_btn.configure(state="normal",text="Sign in"))
                app.focus()
        else:
            
            app.after(0,lambda:self.username_entry.delete(0,ctk.END))
            app.after(0,lambda:self.password_entry.delete(0,ctk.END))
            app.after(0,self.username_entry.configure(placeholder_text="Username not found",placeholder_text_color="red"))
            app.focus()
            
            
            app.after(0,lambda:self.sign_in_btn.configure(state="normal",text="Sign in"))
            
            
            

        

        
        




    def sign_up(self):
        self.widgets_clear_sign_in_and_sign_app()
        self.grid_columnconfigure(0,weight=4)
        self.grid_columnconfigure(1,weight=6)
        self.grid_rowconfigure(0,weight=1)

        self.configure(fg_color=("#F0FDFA","#0A1628"))

        self.login_left_frame = ctk.CTkFrame(self,corner_radius=0,fg_color=("#F0FDFA","#0A1628"))
        self.login_left_frame.grid(row=0,column=1,pady=5,padx=5,sticky="nsew")
        self.login_right_frame = ctk.CTkFrame(self,corner_radius=20,fg_color=("#00C2FF","#0D3358"))
        self.login_right_frame.grid(row=0,column=0,pady=5,padx=5,sticky="nsew")

        # create a sign up box 1 row 1 column
        self.login_left_frame.grid_columnconfigure(0,weight=1)
        self.login_left_frame.grid_rowconfigure(0,weight=1)

        # create a sign box frame
        self.login_up_box = ctk.CTkFrame(self.login_left_frame,corner_radius=30,fg_color=("#FFFFFF","#0F2137"))
        self.login_up_box.grid(row=3,column=0,padx=50,pady=50)

        # create the sign up widgets
        self.login_title_up_label = ctk.CTkLabel(self.login_up_box,text="Sign up",font=self.title_font)
        self.login_title_up_label.grid(row=1,column=0,padx=30,pady=30,sticky="we")

        self.name_up_label = ctk.CTkLabel(self.login_up_box,text="Name",font=self.normal_font)
        self.name_up_label.grid(row=2,column=0,padx=20,pady=20)
        self.name_up_entry = ctk.CTkEntry(self.login_up_box,height=4,font=self.normal_font,width=300,corner_radius=5,placeholder_text="Enter your name")
        self.name_up_entry.grid(row=2,column=1,padx=20,pady=20)
        
        self.username_up_label = ctk.CTkLabel(self.login_up_box,text="Username",font=self.normal_font)
        self.username_up_label.grid(row=3,column=0,padx=20,pady=20)
        self.username_up_entry = ctk.CTkEntry(self.login_up_box,height=4,font=self.normal_font,width=300,corner_radius=5,placeholder_text="Create a username")
        self.username_up_entry.grid(row=3,column=1,padx=20,pady=20)        
        
        self.password_up_label = ctk.CTkLabel(self.login_up_box,text="Password",font=self.normal_font)
        self.password_up_label.grid(row=4,column=0,padx=20,pady=20)
        self.password_up_entry = ctk.CTkEntry(self.login_up_box,height=4,font=self.normal_font,width=300,placeholder_text="Create a new password")
        self.password_up_entry.grid(row=4,column=1,padx=20,pady=20)

        self.password_confirm_label = ctk.CTkLabel(self.login_up_box,text="Confirm password",font=self.normal_font)
        self.password_confirm_label.grid(row=5,column=0,padx=20,pady=20)
        self.password_confirm_entry = ctk.CTkEntry(self.login_up_box,height=4,font=self.normal_font,width=300,placeholder_text="Confirm password")
        self.password_confirm_entry.grid(row=5,column=1,padx=20,pady=20)
        

        self.sign_up_btn = ctk.CTkButton(self.login_up_box,text="Sign up",fg_color="#00C2FF",width=300,corner_radius=25,hover_color="#004C4C",text_color=("white","black"),command=self.sign_up_threading)
        self.sign_up_btn.grid(row=6,column=1,sticky="we",padx=20,pady=20)

        # create acount
        self.sign_up_title_label = ctk.CTkLabel(self.login_left_frame,text="🗿 Create Account",font=self.large_font,text_color=("#00C2FF","white"))
        self.sign_up_title_label.grid(row=2,column=0,sticky="nsew",padx=10,pady=10)

        # RIGHT SIDE HELLO FRIEND frame box
        self.login_right_frame.grid_rowconfigure(0,weight=1)
        self.right_box_frame =ctk.CTkFrame(self.login_right_frame,fg_color="transparent")
        self.right_box_frame.grid(row=0,column=0)


        # Hello friend label sign up
        self.hello_comrade = ctk.CTkLabel(self.right_box_frame,text="Welcome Back!",font=self.large_font,text_color="white")
        self.hello_comrade.grid(row=0,column=0,padx=20,pady=20)

        self.login_comrade = ctk.CTkLabel(self.right_box_frame,text="To keep connected to us please \nSign in with your personal account",font=self.small_font,text_color=("white","#38BDF8"))
        self.login_comrade.grid(row=1,column=0,padx=20,pady=20)

        self.comrade_btn_sign_in =ctk.CTkButton(self.right_box_frame,text="Sign in",font=self.small_font,corner_radius=25,fg_color=("white","white"),text_color=("#00C2FF","black"),hover_color="#004C4C",command=self.login)
        self.comrade_btn_sign_in.grid(row=2,column=0,padx=10,pady=10)

        self.dark_title_btn1 = ctk.CTkButton(self.login_left_frame,text="🌙",font=self.normal_font,text_color=("gray10","white"),fg_color="transparent",hover_color=("#F0FDFA","#0A1628"),command=self.first_dark_statesignup1)
        self.dark_title_btn1.grid(row=1,column=0)

    # DARK MODE AND LIGHT MODE FUNCTION FOR THE SIGN UP SCREEN
    def first_dark_statesignup1(self):
        self.current_mode = ctk.get_appearance_mode()
        if self.current_mode == "Light":
            ctk.set_appearance_mode("dark")
            self.dark_title_btn1.configure(text="☀")
        else:
            ctk.set_appearance_mode("light")
            self.dark_title_btn1.configure(text="🌙")

        

    # Sign up threading
    def sign_up_threading(self):
        self.sign_up_btn.configure(state="disabled",text="signing up")
        threading.Thread(target=self.sign_up_logic,daemon=True).start()
        

    # sign up logic
    def sign_up_logic(self):
        global Master_credentials
        self.stored_name = self.name_up_entry.get()
        self.stored_sign_up_username = self.username_up_entry.get().strip()
        self.stored_sign_up_password = self.password_up_entry.get().strip()
        self.stored_confirm_password = self.password_confirm_entry.get().strip()

        # CLI VERIFICATION
        if len(self.stored_name) >0 and len(self.stored_name) < 100:
            if len(self.stored_sign_up_username) > 5 and len(self.stored_sign_up_username) < 16:
                if len(self.stored_sign_up_password) > 5 and len(self.stored_sign_up_password) < 36:
                    if self.stored_confirm_password == self.stored_sign_up_password:
                        master_add_login_credentials= {self.stored_sign_up_username:{"name":self.stored_name,"password":self.stored_sign_up_password}}
                        Master_credentials.update(master_add_login_credentials)
                        app.after(4,lambda:self.sign_up_btn.configure(state="disabled",text="Successful",fg_color="green"))
                        app.after(0,self.login)
                    else:
                        app.after(0,lambda:self.password_confirm_entry.delete(0,ctk.END))
                        app.after(0,lambda:self.password_confirm_entry.configure(placeholder_text="Password does not match",placeholder_text_color="red"))
                        app.focus()
                        app.after(0,lambda:self.sign_up_btn.configure(state="normal",text="Sign up"))
                else:
                    app.after(0,lambda:self.password_up_entry.delete(0,ctk.END))
                    app.after(0,lambda:self.password_confirm_entry.delete(0,ctk.END))
                    app.after(0,lambda:self.password_up_entry.configure(placeholder_text="Must be 6-35 long",placeholder_text_color="red"))
                    app.focus()
                    app.after(0,lambda:self.sign_up_btn.configure(state="normal",text="Sign up"))
            else:
                app.after(0,lambda:self.username_up_entry.delete(0,ctk.END))
                app.after(0,lambda:self.username_up_entry.configure(placeholder_text="Must be 6-15 long",placeholder_text_color="red"))
                app.after(0,lambda:self.password_up_entry.configure(placeholder_text="Required",placeholder_text_color="red"))
                app.focus()
                app.after(0,lambda:self.sign_up_btn.configure(state="normal",text="Sign up"))
        else:
            app.after(0,lambda:self.name_up_entry.delete(0,ctk.END))
            app.after(0,lambda:self.name_up_entry.configure(placeholder_text="Invalid name",placeholder_text_color="red"))
            app.after(0,lambda:self.username_up_entry.configure(placeholder_text="Required",placeholder_text_color="red"))
            app.after(0,lambda:self.password_up_entry.configure(placeholder_text="Required",placeholder_text_color="red"))
            app.focus()
            app.after(0,lambda:self.sign_up_btn.configure(state="normal",text="Sign up"))
                
                
                    
                    
                        
        
        
        



    # A clear funtion for all widgets
    def widgets_clear_sign_in_and_sign_app(self):
        for widgets in self.winfo_children():
            widgets.destroy()


    # Manin window widgets setup
    def main_window(self):
        self.widgets_clear_sign_in_and_sign_app()
        

        # Create two columns and one row for the main window
        self.grid_columnconfigure(0,weight=0)
        self.grid_columnconfigure(1,weight=1)
        self.grid_rowconfigure(0,weight=1)
        
        # side bar
        self.side_bar_frame = ctk.CTkFrame(self,width=200,fg_color=("#1E40AF","#0D3358"))
        self.side_bar_frame.grid(row=0,column=0,sticky="ns")
        
        # main bar
        self.main_bar_frame = ctk.CTkFrame(self,fg_color="transparent")
        self.main_bar_frame.grid(row=0,column=1,sticky="nsew")


        # Create a column and two rows for the main frame
        self.main_bar_frame.grid_columnconfigure(0,weight=1)
        self.main_bar_frame.grid_rowconfigure(0,weight=0)
        self.main_bar_frame.grid_rowconfigure(1,weight=1)
        
        
        # top bar frame
        self.top_bar_frame = ctk.CTkFrame(self.main_bar_frame,fg_color=("#E8FEF5","#042F2E"))
        self.top_bar_frame.grid(row=0,column=0,sticky="we")

        self.top_frame_label_title = ctk.CTkLabel(self.top_bar_frame,text="",text_color=("#134E4A","#E0F2FE"),font=self.title_font,width=200,height=40)
        self.top_frame_label_title.grid(sticky="w",row=0,column=0,padx=10,pady=10)


        # DISPLAY NAMME
        self.display_fullname_label = Master_credentials[self.stored_username_login]["name"]
        
        


        

        
            
            
        








        
        # content frame
        self.content_bar_frame = ctk.CTkScrollableFrame(self.main_bar_frame,fg_color=("#F0FDFA","#042F2E"))
        self.content_bar_frame.grid(row=1,column=0,sticky="nsew")



        # SIDE BAR BUTTOMS
        self.logo_label = ctk.CTkLabel(self.side_bar_frame,text="🗿",text_color="white",font=self.title_font)
        self.logo_label.grid(row=0,column=0,padx=10,pady=10)

        self.home_btn = ctk.CTkButton(self.side_bar_frame,text="Home",text_color="white",font=self.small_font,bg_color="transparent",corner_radius=20,hover_color=("#1D4ED8","#1E3A8A"),command=self.home_page)
        self.home_btn.grid(row=1,column=0,padx=15,pady=15)

        self.discover_btn = ctk.CTkButton(self.side_bar_frame,text="Discover",text_color="white",font=self.small_font,bg_color="transparent",corner_radius=20,hover_color=("#1D4ED8","#1E3A8A"),command=self.discover_page)
        self.discover_btn.grid(row=2,column=0,padx=15,pady=15)

        self.Movies_btn = ctk.CTkButton(self.side_bar_frame,text="Movies",text_color="white",font=self.small_font,bg_color="transparent",corner_radius=20,hover_color=("#1D4ED8","#1E3A8A"),command=self.movies_page)
        self.Movies_btn.grid(row=3,column=0,padx=15,pady=15)

        self.profile_btn = ctk.CTkButton(self.side_bar_frame,text="Profile",text_color="white",font=self.small_font,bg_color="transparent",corner_radius=20,hover_color=("#1D4ED8","#1E3A8A"),command=self.profile_page)
        self.profile_btn.grid(row=4,column=0,padx=15,pady=15)

        self.settings_btn = ctk.CTkButton(self.side_bar_frame,text="Settings",text_color="white",font=self.small_font,bg_color="transparent",corner_radius=20,hover_color=("#1D4ED8","#1E3A8A"),command=self.settings_page)
        self.settings_btn.grid(row=5,column=0,padx=15,pady=15)

        self.sign_out_btn = ctk.CTkButton(self.side_bar_frame,text="Sign out",text_color="white",font=self.small_font,bg_color="transparent",corner_radius=20,hover_color=("#1D4ED8","#1E3A8A"),command=self.sign_out)
        self.sign_out_btn.grid(row=6,column=0,padx=30,pady=30)

        self.home_page()
        
        


        # top frame
        




    
        

    # home
    def home_page(self):
        self.content_bar_frame.tkraise()
        self.top_frame_label_title.configure(text="Home")
        self.main_bar_frame.grid_rowconfigure(1,weight=1)
        self.content_bar_frame = ctk.CTkScrollableFrame(self.main_bar_frame,fg_color=("#F0FDFA","#042F2E"))
        self.content_bar_frame.grid(row=1,column=0,sticky="nsew")

        self.now = datetime.now()
        self.formartted = self.now.strftime("%A, %B %d")
        self.hour_check = int(self.now.strftime("%H"))
        if self.hour_check < 12:
            self.name_frame_label_title = ctk.CTkLabel(self.content_bar_frame,text=f"Good Morming, {self.display_fullname_label}",text_color=("#134E4A","#E0F2FE"),font=self.normal_font)
            self.name_frame_label_title.grid(sticky="w",row=0,column=0,padx=10,pady=10)
        elif self.hour_check >= 12 and self.hour_check <16:
            self.name_frame_label_title = ctk.CTkLabel(self.content_bar_frame,text=f"Good Afternoon, {self.display_fullname_label}",text_color=("#134E4A","#E0F2FE"),font=self.normal_font)
            self.name_frame_label_title.grid(sticky="w",row=0,column=0,padx=10,pady=10)
        else:
            self.name_frame_label_title = ctk.CTkLabel(self.content_bar_frame,text=f"Good Evening, {self.display_fullname_label}",text_color=("#134E4A","#E0F2FE"),font=self.normal_font)
            self.name_frame_label_title.grid(sticky="w",row=0,column=0,padx=10,pady=10)
            

        
        self.time_label_title = ctk.CTkLabel(self.content_bar_frame,text=self.formartted,text_color=("#5F5E5A","#E0F2FE"),font=self.small_font)
        self.time_label_title.grid(sticky="w",row=1,column=0,padx=10,pady=10)

        # FRAMES
        
        self.card1 = ctk.CTkFrame(self.content_bar_frame,corner_radius=20,bg_color="transparent")
        self.card1.grid(row=4,column=0,sticky="nsew",padx=20,pady=20)
        self.card2 = ctk.CTkFrame(self.content_bar_frame,corner_radius=20,bg_color="transparent")
        self.card2.grid(row=4,column=3,sticky="nsew",padx=20,pady=20)
        self.card3 = ctk.CTkFrame(self.content_bar_frame,corner_radius=20,bg_color="transparent")
        self.card3.grid(row=4,column=6,sticky="nsew",padx=20,pady=20)

        self.movie_label_card = ctk.CTkLabel(self.card1,text="Movies",text_color=("#134E4A","#E0F2FE"),font=self.title_font)
        self.movie_label_card.grid(row=0,column=0,padx=10,pady=10)

        self.movie_label_card = ctk.CTkLabel(self.card2,text="Quotes",text_color=("#134E4A","#E0F2FE"),font=self.title_font)
        self.movie_label_card.grid(row=0,column=0,padx=10,pady=10)

        self.movie_label_card = ctk.CTkLabel(self.card3,text="Jokes saved",text_color=("#134E4A","#E0F2FE"),font=self.title_font)
        self.movie_label_card.grid(row=0,column=0,padx=10,pady=10)
        
        

    def discover_page(self):
        self.content_bar_frame.tkraise()
        self.top_frame_label_title.configure(text="Discover")
        self.main_bar_frame.grid_rowconfigure(1,weight=1)
        self.content_bar_frame = ctk.CTkScrollableFrame(self.main_bar_frame,fg_color=("#F0FDFA","#042F2E"))
        self.content_bar_frame.grid(row=1,column=0,sticky="nsew")

        

        # TABS
        self.tabview = ctk.CTkTabview(self.content_bar_frame,width=800,height=500)
        self.tabview.grid(row=2,column=0,padx=20,pady=20,sticky="nsew")

        # ADD THREE TABS
        self.tabview.add("Movies info")
        self.tabview.add("Zen Quotes")
        self.tabview.add("Random jokes")

        self.tell_joke_btn = ctk.CTkButton(self.tabview,text="Tell me a joke",corner_radius=15,command=self.joke_threading,bg_color="green")
        self.tell_joke_btn.grid(row=0,column=0,padx=20,pady=20)
        self.joke_normal_label = ctk.CTkLabel(self.tabview,text="",font=self.normal_font)
        self.joke_normal_label.grid(padx=10,pady=10,row=1,column=0)
        self.punchline_btn = ctk.CTkButton(self.tabview,text="Reveal punchline",font=self.normal_font,corner_radius=10,command=self.get_punchline,state="disabled")
        self.punchline_btn.grid(padx=10,pady=10,row=2,column=0,rowspan=2)
        self.normal_punchline = ctk.CTkLabel(elf.tabview.add("Rando,text="",font=self.normal_font)
        self.normal_punchline.grid(padx=10,pady=10,row=3,column=0)


    def joke_threading (self):
        self.tell_joke_btn.configure(state="disabled",text="Getting joke")
        threading.Thread(target=self.joke_logic,daemon=True).start()

    def joke_logic(self):
        url = "https://official-joke-api.appspot.com/"
        response = requests.get(f"{url}/random_joke",timeout=5)
        try:
            if response.status_code == 200:
                data =response.json()
                typeo = data['type']
                self.setup = data['setup']
                self.punchline = data['punchline']
            
                app.after(0,lambda:self.joke_normal_label.configure(text=f"{setup}"))
                app.after(0,lambda:self.punchline_btn.configure(state="normal"))
            else:
                app.after(0,lambda:self.joke_normal_label.configure(f"The Comadain is on break (Error:{response.status_code})",text_color="red"))
                app.after(0,lambda:self.tell_joke_btn.configure(state="normal"))
        except requests.exceptions.ConnectionError:
            app.after(0,lambda:self.results_label.configure(text="Error: Please check your Internet connection",font=self.title_font,text_color="red"))
            app.after(0,lambda:self.tell_joke_btn.configure(state="normal"))
            
        except requests.exceptions.HTTPError as p:
            app.after(0,lambda:self.results_label.configure(text= f"Error: {P}",font=self.title_font,text_color="red"))
            app.asfter(0,lambda:self.tell_joke_btn.configure(state="normal"))
            
        except Exception as e:
            app.after(0,lambda:self.results_label.configure(text= f"Error: {e}",font=self.title_font,text_color="red"))
            app.after(0,lambda:self.punchline_btn.configure(state="normal"))

    
    def get_punchline(self):
        self.normal_punchline.configure(text=self.punchline)
        


    def movies_page(self):
        self.content_bar_frame.tkraise()
        self.top_frame_label_title.configure(text="Movies")
        
        self.main_bar_frame.grid_rowconfigure(1,weight=1)
        self.content_bar_frame = ctk.CTkScrollableFrame(self.main_bar_frame,fg_color=("#F0FDFA","#042F2E"))
        self.content_bar_frame.grid(row=1,column=0,sticky="nsew")

        
        self.movies_label = ctk.CTkLabel(self.content_bar_frame,text="Movies")
        self.movies_label.grid(row=1,column=1)

    def profile_page(self):
        self.content_bar_frame.tkraise()
        self.top_frame_label_title.configure(text="Profile")
        
        self.main_bar_frame.grid_rowconfigure(1,weight=1)
        self.content_bar_frame = ctk.CTkScrollableFrame(self.main_bar_frame,fg_color=("#F0FDFA","#042F2E"))
        self.content_bar_frame.grid(row=1,column=0,sticky="nsew")

        self.profile_label = ctk.CTkLabel(self.content_bar_frame,text="Profile")
        self.profile_label.grid(row=1,column=1)

    def settings_page(self):
        self.content_bar_frame.tkraise()
        self.top_frame_label_title.configure(text="Settings")
        self.main_bar_frame.grid_rowconfigure(1,weight=1)
        self.content_bar_frame = ctk.CTkScrollableFrame(self.main_bar_frame,fg_color=("#F0FDFA","#042F2E"))
        self.content_bar_frame.grid(row=1,column=0,sticky="nsew")

        self.settings_label = ctk.CTkLabel(self.content_bar_frame,text="Settings")
        self.settings_label.grid(row=1,column=1)

    def sign_out(self):
        self.widgets_clear_sign_in_and_sign_app()
        self.login()








        
        
        




    
        

        

        
        

        

        
        
        
        
        

        
        


            
        
        


        
                                       

        

        
        
        

        
        

        

        
        



    def destroy_widgets(self):
        pass 
        










app = Layout()
app.mainloop()
