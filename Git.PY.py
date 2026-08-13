# ============================================================
# SMART HOME - VERSION 2
# Interface graphique moderne
# Python + Tkinter
# Programmation Orientée Objet
# ============================================================

import tkinter as tk
from tkinter import messagebox
from datetime import datetime


# ============================================================
# MODES
# ============================================================

MODE_NORMAL = "normal"
MODE_NUIT = "nuit"
MODE_ABSENCE = "absence"


# ============================================================
# UTILISATEURS
# ============================================================

UTILISATEURS = {
    "maryam": "0000",
    "amine": "1111",
    "sara": "2222",
    "youssef": "3333",
    "lina": "4444"
}


# ============================================================
# APPLICATION
# ============================================================

class SmartHomeApp:

    def __init__(self, root):

        self.root = root

        self.root.title("Smart Home")

        self.root.geometry("1250x780")

        self.root.minsize(1100, 700)


        # ----------------------------------------------------
        # ETAT DE LA MAISON
        # ----------------------------------------------------

        self.lampe = False

        self.porte = False

        self.presence = False

        self.alarme = False

        self.temperature = 22

        self.mode = MODE_NORMAL


        # ----------------------------------------------------
        # UTILISATEUR
        # ----------------------------------------------------

        self.utilisateur = ""


        # ----------------------------------------------------
        # HISTORIQUE
        # ----------------------------------------------------

        self.historique = []


        # ----------------------------------------------------
        # VARIABLES INTERFACE
        # ----------------------------------------------------

        self.theme = {}

        self.main_frame = None

        self.content_frame = None

        self.status_frame = None

        self.history_frame = None


        self.login_screen()


    # ========================================================
    # NETTOYER L'INTERFACE
    # ========================================================

    def clear_screen(self):

        for widget in self.root.winfo_children():

            widget.destroy()


    # ========================================================
    # OBTENIR L'HEURE
    # ========================================================

    def get_time(self):

        return datetime.now().strftime("%H:%M:%S")


    # ========================================================
    # OBTENIR LA DATE
    # ========================================================

    def get_date(self):

        maintenant = datetime.now()

        jours = [
            "Lundi",
            "Mardi",
            "Mercredi",
            "Jeudi",
            "Vendredi",
            "Samedi",
            "Dimanche"
        ]

        mois = [
            "janvier",
            "février",
            "mars",
            "avril",
            "mai",
            "juin",
            "juillet",
            "août",
            "septembre",
            "octobre",
            "novembre",
            "décembre"
        ]

        return (
            f"{jours[maintenant.weekday()]} "
            f"{maintenant.day} "
            f"{mois[maintenant.month - 1]} "
            f"{maintenant.year}"
        )


    # ========================================================
    # PERIODE
    # ========================================================

    def get_period(self):

        heure = datetime.now().hour

        if 6 <= heure < 12:

            return "☀️ Matin"

        elif 12 <= heure < 18:

            return "🌤️ Journée"

        elif 18 <= heure < 22:

            return "🌅 Soir"

        else:

            return "🌙 Nuit"


    # ========================================================
    # NOM DU MODE
    # ========================================================

    def get_mode_name(self):

        if self.mode == MODE_NORMAL:

            return "NORMAL"

        if self.mode == MODE_NUIT:

            return "NUIT"

        if self.mode == MODE_ABSENCE:

            return "ABSENCE"

        return "INCONNU"


    # ========================================================
    # THEME
    # ========================================================

    def get_theme(self):

        # ----------------------------------------------------
        # ALARME
        # ----------------------------------------------------

        if self.alarme:

            return {

                "background": "#2b0b0b",

                "sidebar": "#450a0a",

                "card": "#541313",

                "header": "#7f1d1d",

                "text": "#ffffff",

                "secondary": "#fecaca",

                "accent": "#ef4444",

                "button": "#dc2626",

                "success": "#22c55e"

            }


        # ----------------------------------------------------
        # MODE NUIT
        # ----------------------------------------------------

        if self.mode == MODE_NUIT:

            return {

                "background": "#0b1120",

                "sidebar": "#111827",

                "card": "#172033",

                "header": "#111827",

                "text": "#f8fafc",

                "secondary": "#94a3b8",

                "accent": "#3b82f6",

                "button": "#2563eb",

                "success": "#22c55e"

            }


        # ----------------------------------------------------
        # MODE ABSENCE
        # ----------------------------------------------------

        if self.mode == MODE_ABSENCE:

            return {

                "background": "#111827",

                "sidebar": "#1f2937",

                "card": "#273449",

                "header": "#1f2937",

                "text": "#f8fafc",

                "secondary": "#9ca3af",

                "accent": "#64748b",

                "button": "#475569",

                "success": "#22c55e"

            }


        # ----------------------------------------------------
        # MODE NORMAL - SELON L'HEURE
        # ----------------------------------------------------

        heure = datetime.now().hour


        # MATIN

        if 6 <= heure < 12:

            return {

                "background": "#e0f2fe",

                "sidebar": "#0284c7",

                "card": "#ffffff",

                "header": "#0284c7",

                "text": "#0f172a",

                "secondary": "#64748b",

                "accent": "#0ea5e9",

                "button": "#0284c7",

                "success": "#16a34a"

            }


        # JOURNEE

        if 12 <= heure < 18:

            return {

                "background": "#f8fafc",

                "sidebar": "#0369a1",

                "card": "#ffffff",

                "header": "#0369a1",

                "text": "#0f172a",

                "secondary": "#64748b",

                "accent": "#0284c7",

                "button": "#0369a1",

                "success": "#16a34a"

            }


        # SOIR

        if 18 <= heure < 22:

            return {

                "background": "#f5f3ff",

                "sidebar": "#6d28d9",

                "card": "#ffffff",

                "header": "#6d28d9",

                "text": "#1e1b4b",

                "secondary": "#6b7280",

                "accent": "#8b5cf6",

                "button": "#7c3aed",

                "success": "#16a34a"

            }


        # NUIT

        return {

            "background": "#172554",

            "sidebar": "#0f172a",

            "card": "#1e3a5f",

            "header": "#0f172a",

            "text": "#ffffff",

            "secondary": "#bfdbfe",

            "accent": "#60a5fa",

            "button": "#2563eb",

            "success": "#22c55e"

        }


    # ========================================================
    # HISTORIQUE
    # ========================================================

    def add_history(self, text):

        evenement = f"{self.get_time()}   •   {text}"

        self.historique.insert(0, evenement)

        if len(self.historique) > 7:

            self.historique.pop()


    # ========================================================
    # LOGIN
    # ========================================================

    def login_screen(self):

        self.clear_screen()

        self.root.configure(bg="#e0f2fe")


        container = tk.Frame(

            self.root,

            bg="#ffffff",

            padx=55,

            pady=45

        )

        container.place(

            relx=0.5,

            rely=0.5,

            anchor="center"

        )


        # TITRE

        tk.Label(

            container,

            text="🏠",

            font=("Segoe UI", 40),

            bg="white"

        ).pack()


        tk.Label(

            container,

            text="SMART HOME",

            font=("Segoe UI", 26, "bold"),

            fg="#0284c7",

            bg="white"

        ).pack()


        tk.Label(

            container,

            text="Smart Home Management System",

            font=("Segoe UI", 10),

            fg="#64748b",

            bg="white"

        ).pack(pady=(0, 30))


        # USERNAME

        tk.Label(

            container,

            text="Nom d'utilisateur",

            font=("Segoe UI", 10, "bold"),

            bg="white",

            fg="#334155"

        ).pack(anchor="w")


        self.username_entry = tk.Entry(

            container,

            font=("Segoe UI", 12),

            width=32,

            relief="solid",

            bd=1

        )

        self.username_entry.pack(

            pady=(6, 15),

            ipady=8

        )


        # PASSWORD

        tk.Label(

            container,

            text="Mot de passe",

            font=("Segoe UI", 10, "bold"),

            bg="white",

            fg="#334155"

        ).pack(anchor="w")


        self.password_entry = tk.Entry(

            container,

            font=("Segoe UI", 12),

            width=32,

            show="*",

            relief="solid",

            bd=1

        )

        self.password_entry.pack(

            pady=(6, 20),

            ipady=8

        )


        # BUTTON

        tk.Button(

            container,

            text="SE CONNECTER  →",

            command=self.login,

            font=("Segoe UI", 11, "bold"),

            bg="#0284c7",

            fg="white",

            activebackground="#0369a1",

            activeforeground="white",

            relief="flat",

            cursor="hand2",

            pady=12

        ).pack(fill="x")


        tk.Label(

            container,

            text="5 utilisateurs disponibles",

            font=("Segoe UI", 9),

            fg="#94a3b8",

            bg="white"

        ).pack(pady=(20, 0))


        self.username_entry.focus()


    # ========================================================
    # LOGIN
    # ========================================================

    def login(self):

        username = self.username_entry.get().lower().strip()

        password = self.password_entry.get()


        if username in UTILISATEURS and UTILISATEURS[username] == password:

            self.utilisateur = username

            self.add_history(

                f"Connexion de {username.capitalize()}"

            )

            self.dashboard()

        else:

            messagebox.showerror(

                "Connexion",

                "Nom d'utilisateur ou mot de passe incorrect."

            )


    # ========================================================
    # DASHBOARD
    # ========================================================

    def dashboard(self):

        self.clear_screen()

        self.theme = self.get_theme()

        self.root.configure(

            bg=self.theme["background"]

        )


        # ----------------------------------------------------
        # SIDEBAR
        # ----------------------------------------------------

        self.create_sidebar()


        # ----------------------------------------------------
        # CONTENU
        # ----------------------------------------------------

        self.content_frame = tk.Frame(

            self.root,

            bg=self.theme["background"]

        )

        self.content_frame.pack(

            side="left",

            fill="both",

            expand=True

        )


        # HEADER

        self.create_header()


        # MAIN

        self.create_main_content()


        self.update_clock()


    # ========================================================
    # SIDEBAR
    # ========================================================

    def create_sidebar(self):

        sidebar = tk.Frame(

            self.root,

            bg=self.theme["sidebar"],

            width=220

        )

        sidebar.pack(

            side="left",

            fill="y"

        )

        sidebar.pack_propagate(False)


        # LOGO

        tk.Label(

            sidebar,

            text="🏠",

            font=("Segoe UI", 35),

            bg=self.theme["sidebar"],

            fg="white"

        ).pack(pady=(35, 5))


        tk.Label(

            sidebar,

            text="SMART HOME",

            font=("Segoe UI", 15, "bold"),

            bg=self.theme["sidebar"],

            fg="white"

        ).pack()


        tk.Label(

            sidebar,

            text="CONTROL CENTER",

            font=("Segoe UI", 8),

            bg=self.theme["sidebar"],

            fg="#bae6fd"

        ).pack(pady=(0, 40))


        # MENU

        self.sidebar_item(

            sidebar,

            "⌂",

            "Dashboard"

        )


        self.sidebar_item(

            sidebar,

            "💡",

            "Éclairage"

        )


        self.sidebar_item(

            sidebar,

            "🔒",

            "Sécurité"

        )


        self.sidebar_item(

            sidebar,

            "⚙️",

            "Paramètres"

        )


        # BOTTOM

        tk.Frame(

            sidebar,

            bg=self.theme["sidebar"]

        ).pack(

            fill="both",

            expand=True

        )


        tk.Button(

            sidebar,

            text="↪  Déconnexion",

            command=self.logout,

            font=("Segoe UI", 10, "bold"),

            bg=self.theme["sidebar"],

            fg="white",

            activebackground=self.theme["sidebar"],

            activeforeground="white",

            relief="flat",

            cursor="hand2"

        ).pack(

            pady=25

        )


    # ========================================================
    # ELEMENT SIDEBAR
    # ========================================================

    def sidebar_item(self, parent, icon, text):

        frame = tk.Frame(

            parent,

            bg=self.theme["sidebar"],

            padx=25,

            pady=12

        )

        frame.pack(fill="x")


        tk.Label(

            frame,

            text=icon,

            font=("Segoe UI", 15),

            bg=self.theme["sidebar"],

            fg="white"

        ).pack(side="left")


        tk.Label(

            frame,

            text=text,

            font=("Segoe UI", 10),

            bg=self.theme["sidebar"],

            fg="#e0f2fe"

        ).pack(

            side="left",

            padx=12

        )


    # ========================================================
    # HEADER
    # ========================================================

    def create_header(self):

        header = tk.Frame(

            self.content_frame,

            bg=self.theme["header"],

            height=75

        )

        header.pack(fill="x")

        header.pack_propagate(False)


        # TITRE

        tk.Label(

            header,

            text="Tableau de bord",

            font=("Segoe UI", 20, "bold"),

            bg=self.theme["header"],

            fg="white"

        ).pack(

            side="left",

            padx=30

        )


        # INFOS

        info = tk.Frame(

            header,

            bg=self.theme["header"]

        )

        info.pack(

            side="right",

            padx=25

        )


        self.date_label = tk.Label(

            info,

            font=("Segoe UI", 9),

            bg=self.theme["header"],

            fg="#dbeafe"

        )

        self.date_label.pack(side="left", padx=10)


        self.period_label = tk.Label(

            info,

            font=("Segoe UI", 10, "bold"),

            bg=self.theme["header"],

            fg="white"

        )

        self.period_label.pack(side="left", padx=10)


        self.clock_label = tk.Label(

            info,

            font=("Segoe UI", 11, "bold"),

            bg=self.theme["header"],

            fg="white"

        )

        self.clock_label.pack(side="left", padx=10)


        tk.Label(

            info,

            text=f"👤 {self.utilisateur.capitalize()}",

            font=("Segoe UI", 10, "bold"),

            bg=self.theme["header"],

            fg="white"

        ).pack(side="left", padx=10)


    # ========================================================
    # CONTENU PRINCIPAL
    # ========================================================

    def create_main_content(self):

        canvas = tk.Canvas(

            self.content_frame,

            bg=self.theme["background"],

            highlightthickness=0

        )

        canvas.pack(

            fill="both",

            expand=True

        )


        frame = tk.Frame(

            canvas,

            bg=self.theme["background"],

            padx=30,

            pady=25

        )

        canvas.create_window(

            (0, 0),

            window=frame,

            anchor="nw"

        )


        # ----------------------------------------------------
        # BIENVENUE
        # ----------------------------------------------------

        tk.Label(

            frame,

            text=f"Bonjour {self.utilisateur.capitalize()} 👋",

            font=("Segoe UI", 24, "bold"),

            bg=self.theme["background"],

            fg=self.theme["text"]

        ).pack(anchor="w")


        tk.Label(

            frame,

            text="Voici l'état actuel de votre maison.",

            font=("Segoe UI", 10),

            bg=self.theme["background"],

            fg=self.theme["secondary"]

        ).pack(

            anchor="w",

            pady=(3, 20)

        )


        # ----------------------------------------------------
        # STATUS
        # ----------------------------------------------------

        self.create_status_section(frame)


        # ----------------------------------------------------
        # APPAREILS
        # ----------------------------------------------------

        tk.Label(

            frame,

            text="Mes appareils",

            font=("Segoe UI", 17, "bold"),

            bg=self.theme["background"],

            fg=self.theme["text"]

        ).pack(

            anchor="w",

            pady=(25, 12)

        )


        devices = tk.Frame(

            frame,

            bg=self.theme["background"]

        )

        devices.pack(fill="x")


        devices.columnconfigure(0, weight=1)

        devices.columnconfigure(1, weight=1)


        self.create_light_card(

            devices,

            0,

            0

        )


        self.create_door_card(

            devices,

            0,

            1

        )


        self.create_temperature_card(

            devices,

            1,

            0

        )


        self.create_security_card(

            devices,

            1,

            1

        )


        # ----------------------------------------------------
        # HISTORIQUE
        # ----------------------------------------------------

        self.create_history(frame)


        frame.update_idletasks()

        canvas.configure(

            scrollregion=canvas.bbox("all")

        )


    # ========================================================
    # SECTION ETAT
    # ========================================================

    def create_status_section(self, parent):

        self.status_frame = tk.Frame(

            parent,

            bg=self.theme["card"],

            padx=20,

            pady=18

        )

        self.status_frame.pack(fill="x")


        # MODE

        mode = self.get_mode_name()


        if mode == "NORMAL":

            mode_text = "☀️  Mode Normal"

        elif mode == "NUIT":

            mode_text = "🌙  Mode Nuit"

        else:

            mode_text = "🏠  Mode Absence"


        tk.Label(

            self.status_frame,

            text=mode_text,

            font=("Segoe UI", 13, "bold"),

            bg=self.theme["card"],

            fg=self.theme["accent"]

        ).pack(

            side="left",

            padx=10

        )


        # SEPARATEUR

        tk.Label(

            self.status_frame,

            text="│",

            bg=self.theme["card"],

            fg=self.theme["secondary"]

        ).pack(side="left")


        # SECURITE

        if self.alarme:

            security_text = "🚨 ALARME ACTIVE"

            security_color = "#ef4444"

        elif self.presence:

            security_text = "🟠 Présence détectée"

            security_color = "#f97316"

        else:

            security_text = "🟢 Maison sécurisée"

            security_color = self.theme["success"]


        tk.Label(

            self.status_frame,

            text=security_text,

            font=("Segoe UI", 11, "bold"),

            bg=self.theme["card"],

            fg=security_color

        ).pack(

            side="left",

            padx=15

        )


        # BOUTON MODE

        tk.Button(

            self.status_frame,

            text="⚙️ Changer le mode",

            command=self.change_mode,

            font=("Segoe UI", 9, "bold"),

            bg=self.theme["button"],

            fg="white",

            relief="flat",

            cursor="hand2",

            padx=15,

            pady=7

        ).pack(side="right")


    # ========================================================
    # CARTE GENERALE
    # ========================================================

    def device_card(self, parent, row, column):

        card = tk.Frame(

            parent,

            bg=self.theme["card"],

            padx=20,

            pady=18

        )

        card.grid(

            row=row,

            column=column,

            sticky="nsew",

            padx=6,

            pady=6

        )

        return card


    # ========================================================
    # CARTE LAMPE
    # ========================================================

    def create_light_card(self, parent, row, column):

        card = self.device_card(

            parent,

            row,

            column

        )


        top = tk.Frame(

            card,

            bg=self.theme["card"]

        )

        top.pack(fill="x")


        tk.Label(

            top,

            text="💡",

            font=("Segoe UI", 30),

            bg=self.theme["card"]

        ).pack(side="left")


        info = tk.Frame(

            top,

            bg=self.theme["card"]

        )

        info.pack(

            side="left",

            padx=15

        )


        tk.Label(

            info,

            text="Éclairage",

            font=("Segoe UI", 14, "bold"),

            bg=self.theme["card"],

            fg=self.theme["text"]

        ).pack(anchor="w")


        status = "Allumée" if self.lampe else "Éteinte"


        tk.Label(

            info,

            text=status,

            font=("Segoe UI", 10),

            bg=self.theme["card"],

            fg=self.theme["secondary"]

        ).pack(anchor="w")


        # SWITCH

        self.create_switch(

            card,

            self.lampe,

            self.toggle_light

        )


    # ========================================================
    # SWITCH
    # ========================================================

    def create_switch(self, parent, state, command):

        button = tk.Button(

            parent,

            text="  ON  " if state else "  OFF  ",

            command=command,

            font=("Segoe UI", 10, "bold"),

            bg="#16a34a" if state else "#64748b",

            fg="white",

            activeforeground="white",

            relief="flat",

            cursor="hand2",

            padx=18,

            pady=7

        )

        button.pack(

            anchor="e",

            pady=(12, 0)

        )


    # ========================================================
    # PORTE
    # ========================================================

    def create_door_card(self, parent, row, column):

        card = self.device_card(

            parent,

            row,

            column

        )


        tk.Label(

            card,

            text="🚪",

            font=("Segoe UI", 30),

            bg=self.theme["card"]

        ).pack(side="left")


        info = tk.Frame(

            card,

            bg=self.theme["card"]

        )

        info.pack(

            side="left",

            padx=15

        )


        tk.Label(

            info,

            text="Porte principale",

            font=("Segoe UI", 14, "bold"),

            bg=self.theme["card"],

            fg=self.theme["text"]

        ).pack(anchor="w")


        state = "Ouverte" if self.porte else "Fermée"


        tk.Label(

            info,

            text=state,

            font=("Segoe UI", 10),

            bg=self.theme["card"],

            fg=self.theme["secondary"]

        ).pack(anchor="w")


        button_text = "FERMER" if self.porte else "OUVRIR"


        tk.Button(

            card,

            text=button_text,

            command=self.toggle_door,

            font=("Segoe UI", 9, "bold"),

            bg=self.theme["button"],

            fg="white",

            relief="flat",

            cursor="hand2",

            padx=15,

            pady=7

        ).pack(

            side="right"

        )


    # ========================================================
    # TEMPERATURE
    # ========================================================

    def create_temperature_card(self, parent, row, column):

        card = self.device_card(

            parent,

            row,

            column

        )


        tk.Label(

            card,

            text="🌡️",

            font=("Segoe UI", 30),

            bg=self.theme["card"]

        ).pack(side="left")


        info = tk.Frame(

            card,

            bg=self.theme["card"]

        )

        info.pack(

            side="left",

            padx=15

        )


        tk.Label(

            info,

            text="Température",

            font=("Segoe UI", 14, "bold"),

            bg=self.theme["card"],

            fg=self.theme["text"]

        ).pack(anchor="w")


        tk.Label(

            info,

            text=f"{self.temperature} °C",

            font=("Segoe UI", 16, "bold"),

            bg=self.theme["card"],

            fg=self.theme["accent"]

        ).pack(anchor="w")


        controls = tk.Frame(

            card,

            bg=self.theme["card"]

        )

        controls.pack(

            side="right"

        )


        tk.Button(

            controls,

            text="−",

            command=self.decrease_temperature,

            font=("Segoe UI", 14, "bold"),

            bg=self.theme["button"],

            fg="white",

            relief="flat",

            width=3

        ).pack(side="left", padx=2)


        tk.Button(

            controls,

            text="+",

            command=self.increase_temperature,

            font=("Segoe UI", 14, "bold"),

            bg=self.theme["button"],

            fg="white",

            relief="flat",

            width=3

        ).pack(side="left", padx=2)


    # ========================================================
    # SECURITE
    # ========================================================

    def create_security_card(self, parent, row, column):

        card = self.device_card(

            parent,

            row,

            column

        )


        tk.Label(

            card,

            text="🛡️",

            font=("Segoe UI", 30),

            bg=self.theme["card"]

        ).pack(side="left")


        info = tk.Frame(

            card,

            bg=self.theme["card"]

        )

        info.pack(

            side="left",

            padx=15

        )


        tk.Label(

            info,

            text="Sécurité",

            font=("Segoe UI", 14, "bold"),

            bg=self.theme["card"],

            fg=self.theme["text"]

        ).pack(anchor="w")


        if self.alarme:

            text = "🚨 ALARME ACTIVE"

            color = "#ef4444"

        elif self.presence:

            text = "🟠 Présence détectée"

            color = "#f97316"

        else:

            text = "🟢 Tout est normal"

            color = self.theme["success"]


        tk.Label(

            info,

            text=text,

            font=("Segoe UI", 10, "bold"),

            bg=self.theme["card"],

            fg=color

        ).pack(anchor="w")


        tk.Button(

            card,

            text="VÉRIFIER",

            command=self.check_security,

            font=("Segoe UI", 9, "bold"),

            bg=self.theme["button"],

            fg="white",

            relief="flat",

            cursor="hand2",

            padx=15,

            pady=7

        ).pack(

            side="right"

        )


    # ========================================================
    # HISTORIQUE
    # ========================================================

    def create_history(self, parent):

        tk.Label(

            parent,

            text="Activité récente",

            font=("Segoe UI", 17, "bold"),

            bg=self.theme["background"],

            fg=self.theme["text"]

        ).pack(

            anchor="w",

            pady=(25, 10)

        )


        self.history_frame = tk.Frame(

            parent,

            bg=self.theme["card"],

            padx=20,

            pady=12

        )

        self.history_frame.pack(fill="x")


        if not self.historique:

            tk.Label(

                self.history_frame,

                text="Aucune activité.",

                font=("Segoe UI", 10),

                bg=self.theme["card"],

                fg=self.theme["secondary"]

            ).pack(anchor="w")

        else:

            for item in self.historique:

                tk.Label(

                    self.history_frame,

                    text="• " + item,

                    font=("Segoe UI", 9),

                    bg=self.theme["card"],

                    fg=self.theme["text"]

                ).pack(

                    anchor="w",

                    pady=2

                )


    # ========================================================
    # LAMPE
    # ========================================================

    def toggle_light(self):

        if self.alarme:

            messagebox.showwarning(

                "Sécurité",

                "Impossible de modifier l'éclairage pendant l'alarme."

            )

            return


        self.lampe = not self.lampe


        if self.lampe:

            self.add_history("💡 Lampe allumée")

        else:

            self.add_history("💡 Lampe éteinte")


        self.dashboard()


    # ========================================================
    # PORTE
    # ========================================================

    def toggle_door(self):

        if self.alarme:

            messagebox.showwarning(

                "Sécurité",

                "Impossible de modifier la porte pendant l'alarme."

            )

            return


        self.porte = not self.porte


        if self.porte:

            self.add_history("🚪 Porte ouverte")

        else:

            self.add_history("🚪 Porte fermée")


        # Vérification intrusion

        if self.detect_intrusion():

            self.activate_alarm()

            return


        self.dashboard()


    # ========================================================
    # TEMPERATURE +
    # ========================================================

    def increase_temperature(self):

        if self.temperature < 30:

            self.temperature += 1

            self.add_history(

                f"🌡️ Température : {self.temperature} °C"

            )

            self.dashboard()


    # ========================================================
    # TEMPERATURE -
    # ========================================================

    def decrease_temperature(self):

        if self.temperature > 10:

            self.temperature -= 1

            self.add_history(

                f"🌡️ Température : {self.temperature} °C"

            )

            self.dashboard()


    # ========================================================
    # DETECTION INTRUSION
    # ========================================================

    def detect_intrusion(self):

        return (

            self.mode == MODE_ABSENCE

            and self.presence

            and self.porte

        )


    # ========================================================
    # SECURITE
    # ========================================================

    def check_security(self):

        # Simulation de présence

        reponse = messagebox.askyesno(

            "Détection",

            "Un mouvement est-il détecté ?"

        )


        self.presence = reponse


        if self.detect_intrusion():

            self.activate_alarm()

        else:

            self.add_history(

                "🛡️ Vérification : aucune intrusion"

            )

            self.dashboard()


            messagebox.showinfo(

                "Sécurité",

                "🟢 Aucun problème détecté."

            )


    # ========================================================
    # ALARME
    # ========================================================

    def activate_alarm(self):

        self.alarme = True

        self.lampe = False

        self.porte = False


        self.add_history(

            "🚨 INTRUSION DÉTECTÉE - ALARME ACTIVÉE"

        )


        self.dashboard()


        messagebox.showerror(

            "🚨 ALERTE",

            "INTRUSION DÉTECTÉE !\n\n"
            "L'alarme est activée."

        )


    # ========================================================
    # CHANGER MODE
    # ========================================================

    def change_mode(self):

        if self.alarme:

            messagebox.showwarning(

                "Sécurité",

                "Désactivez l'alarme avant de changer de mode."

            )

            return


        window = tk.Toplevel(self.root)

        window.title("Choisir le mode")

        window.geometry("450x450")

        window.resizable(False, False)

        window.configure(

            bg=self.theme["background"]

        )

        window.transient(self.root)

        window.grab_set()


        tk.Label(

            window,

            text="⚙️",

            font=("Segoe UI", 35),

            bg=self.theme["background"],

            fg=self.theme["accent"]

        ).pack(pady=(25, 0))


        tk.Label(

            window,

            text="Choisir le mode",

            font=("Segoe UI", 20, "bold"),

            bg=self.theme["background"],

            fg=self.theme["text"]

        ).pack()


        tk.Label(

            window,

            text=f"Mode actuel : {self.get_mode_name()}",

            font=("Segoe UI", 10),

            bg=self.theme["background"],

            fg=self.theme["secondary"]

        ).pack(pady=(5, 20))


        self.mode_button(

            window,

            "☀️  MODE NORMAL",

            MODE_NORMAL,

            "#0284c7"

        )


        self.mode_button(

            window,

            "🌙  MODE NUIT",

            MODE_NUIT,

            "#2563eb"

        )


        self.mode_button(

            window,

            "🏠  MODE ABSENCE",

            MODE_ABSENCE,

            "#475569"

        )


    # ========================================================
    # BOUTON MODE
    # ========================================================

    def mode_button(

        self,

        parent,

        text,

        mode,

        color

    ):

        tk.Button(

            parent,

            text=text,

            command=lambda:

            self.apply_mode(

                mode,

                parent

            ),

            font=("Segoe UI", 11, "bold"),

            bg=color,

            fg="white",

            relief="flat",

            cursor="hand2",

            pady=12

        ).pack(

            fill="x",

            padx=60,

            pady=6

        )


    # ========================================================
    # APPLIQUER MODE
    # ========================================================

    def apply_mode(self, new_mode, window):

        old_mode = self.get_mode_name()

        self.mode = new_mode

        new_mode_name = self.get_mode_name()


        # ----------------------------------------------------
        # MODE NUIT
        # ----------------------------------------------------

        if self.mode == MODE_NUIT:

            self.lampe = False

            self.add_history(

                "🌙 Mode Nuit activé"

            )


        # ----------------------------------------------------
        # MODE ABSENCE
        # ----------------------------------------------------

        elif self.mode == MODE_ABSENCE:

            self.lampe = False

            self.porte = False

            self.presence = False

            self.add_history(

                "🏠 Mode Absence activé"

            )


        # ----------------------------------------------------
        # NORMAL
        # ----------------------------------------------------

        else:

            self.add_history(

                "☀️ Mode Normal activé"

            )


        window.destroy()

        self.dashboard()


        messagebox.showinfo(

            "Mode modifié",

            f"Mode : {old_mode}\n"
            f"→ {new_mode_name}"

        )


    # ========================================================
    # HORLOGE
    # ========================================================

    def update_clock(self):

        if hasattr(self, "clock_label"):

            if self.clock_label.winfo_exists():

                self.clock_label.config(

                    text=f"🕒 {self.get_time()}"

                )


        if hasattr(self, "date_label"):

            if self.date_label.winfo_exists():

                self.date_label.config(

                    text=f"📅 {self.get_date()}"

                )


        if hasattr(self, "period_label"):

            if self.period_label.winfo_exists():

                self.period_label.config(

                    text=self.get_period()

                )


        self.root.after(

            1000,

            self.update_clock

        )


    # ========================================================
    # DECONNEXION
    # ========================================================

    def logout(self):

        response = messagebox.askyesno(

            "Déconnexion",

            "Voulez-vous vous déconnecter ?"

        )


        if response:

            self.add_history(

                f"Déconnexion de {self.utilisateur.capitalize()}"

            )

            self.utilisateur = ""

            self.login_screen()


# ============================================================
# LANCEMENT
# ============================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = SmartHomeApp(root)

    root.mainloop()

