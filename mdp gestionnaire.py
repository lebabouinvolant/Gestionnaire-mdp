import customtkinter # type: ignore
import pickle
import os
import hashlib
import secrets
import string
import pyperclip # type: ignore
import datetime
from Crypto.Cipher import AES # type: ignore
from Crypto.Util.Padding import unpad # type: ignore
from Crypto.Util.Padding import pad # type: ignore

allLogins = [None, None] #First is for hashed password, second for InitialisationVector, and all the others for passwords
allFrames = []
IsInManager = False

def DatabaseStart():
    print(Path)
    myfile = open(Path, 'ab')
    myfile.close()
    if os.path.getsize(Path) > 0:
        file = open(Path, 'rb')
        allLogins[:] = pickle.load(file)
        file.close()
    root.columnconfigure(0, weight=1)
    root.rowconfigure(0, weight=1)
    for element in  root.winfo_children():
        element.destroy()
    QuitDatabaseButton = customtkinter.CTkButton(master=root, text="Retourner au menu", command=QuitDatabase)
    QuitDatabaseButton.grid(column=0, row=0, sticky="nw", padx=40, pady=40)
    if allLogins[0] != None:
        MessageTxt = customtkinter.CTkLabel(master=root, text="Entrez le mot de passe", pady=200, font=(tuple, 40))
        MessageTxt.grid(column=0, row=0, sticky="n")
        Entry = customtkinter.CTkEntry(root, placeholder_text="Mot de passe", show="*")
        Entry.grid(column=0, row=0)
        Button = customtkinter.CTkButton(master=root, text="Vérifier le mot de passe",command= lambda: CheckMasterKey(Entry.get()))
        Button.grid(column=0, row=0, sticky="s", pady=100)
    else:
        MessageTxt = customtkinter.CTkLabel(master=root, text="Bienvenue dans votre gestionnaire de mot de passe, \nveuillez entrer le mot de passe de dévérouillage pour votre base de donnée \n(un mot de passe fort est très fortement recommandé!)", font=(tuple, 30), pady=100)
        MessageTxt.grid(column=0, row=0, sticky="n")
        Entry = customtkinter.CTkEntry(root, placeholder_text="Mot de passe", show="*")
        Entry.grid(column=0, row=0)
        Button = customtkinter.CTkButton(master=root, text="Valider le mot de passe (pensez bien à le noter quelque part!)", command= lambda: AddMasterKey(Entry.get()))
        Button.grid(column=0, row=0, sticky="s", pady=100)

def Start(First = True) :
    for element in  root.winfo_children():
        element.destroy()
    root.columnconfigure(0, weight=1)
    root.rowconfigure(0, weight=1)
    customtkinter.set_appearance_mode("dark")
    root.geometry(str(root.winfo_screenwidth()) + "x" + str(root.winfo_screenheight()))
    if First:
        MessageTxt = customtkinter.CTkLabel(master=root, text="Bienvenue dans votre gestionnaire de mot de passe", pady=200, font=(tuple, 40))
        MessageTxt.grid(column=0, row=0, sticky="n")
    else:
        MessageTxt = customtkinter.CTkLabel(master=root, text="La base de donnée a été fermée pour cause d'inactivité (5 min)", pady=200, font=(tuple, 40))
        MessageTxt.grid(column=0, row=0, sticky="n")

    CreateButton = customtkinter.CTkButton(master=root, text="Créer une base de données", command=lambda: CreateOrOpenDatabase(True), width=140, height=28, font=(tuple, 30))
    CreateButton.grid(column=0, row=1, sticky="e", padx=150)
    OpenButton = customtkinter.CTkButton(master=root, text="Ouvrir une base de données", command=lambda: CreateOrOpenDatabase(False), width=140, height=28, font=(tuple, 30))
    OpenButton.grid(column=0, row=1, sticky="w", padx=150)

    Message2Txt = customtkinter.CTkLabel(master=root, text="Veuillez ouvrir ou créer une base de données", pady=200, font=(tuple, 30))
    Message2Txt.grid(column=0, row=2)


def CreateOrOpenDatabase(Create = False):
    global Path
    if Create:
        Path = customtkinter.filedialog.asksaveasfilename(filetypes=[("Créer un fichier .pickle", "*.mdp")])
    else:
        Path = customtkinter.filedialog.askopenfilename(filetypes=[("Ouvrir un fichier .pickle", "*.mdp")])
    if Path == None:
        return
    elif Path.endswith(".mdp"):
        DatabaseStart()
    else:
        Path = Path + ".mdp"
        DatabaseStart()


def AddUI(Key):
    root.rowconfigure(0, weight=1)
    for element in  root.winfo_children():
        element.destroy()
    MessageTxt = customtkinter.CTkLabel(master=root, text="Entrez les nouveaux identifiants", pady=200, font=(tuple, 40))
    MessageTxt.grid(column=0, row=0, sticky="n")    
    Entry = customtkinter.CTkEntry(root, placeholder_text="Titre du mot de passe (provenance)", width=250)
    Entry.grid(column=0, row=1)
    Entry1 = customtkinter.CTkEntry(root, placeholder_text="Identifiant", width=250)
    Entry1.grid(column=0, row=2)
    Entry2 = customtkinter.CTkEntry(root, placeholder_text="Mot de passe")
    Entry2.grid(column=0, row=3)
    RandomButton = customtkinter.CTkButton(master=root, text="Générer un mot de passe aléatoire", command= lambda: GenerateRandomPassword(Entry2))
    RandomButton.grid(column=0, row=3, padx=(400, 0))
    Button = customtkinter.CTkButton(master=root, text="Enregistrer", command= lambda: AddLogin(Entry.get(), Entry1.get(), Entry2.get(), Key))
    Button.grid(column=0, row=4, sticky="s", pady=100)

def GenerateRandomPassword(PasswordEntry):
    PasswordEntry.delete(first_index=0, last_index=len(PasswordEntry.get()) + 1)
    PasswordEntry.insert(0, ''.join(secrets.choice(string.printable) for i in range(16)))

def MainUI(Key):
    global IsInManager
    IsInManager = True
    reset_timer()
    for element in  root.winfo_children():
        element.destroy()
    TheFrame = customtkinter.CTkScrollableFrame(root, height=root._current_height - 20, width=root._current_width - 20, fg_color="transparent")
    TheFrame.grid(column=0, row=0, sticky='ew')
    TheFrame.rowconfigure(0, weight=0)
    TheFrame.columnconfigure(0, weight=1)
    root.bind_all('<Any-KeyPress>', reset_timer)
    root.bind_all('<Any-ButtonPress>', reset_timer)
    PasswordText = customtkinter.CTkLabel(master=TheFrame, text="Mots de passe", pady=20, font=(tuple, 40))
    PasswordText.grid(column=0, row=0)
    AddLoginButton = customtkinter.CTkButton(master=TheFrame, text="Ajouter un mot de passe", command=lambda: AddUI(Key))
    AddLoginButton.grid(column=0, row=0, sticky="e", padx=20)
    QuitDatabaseButton = customtkinter.CTkButton(master=TheFrame, text="Quitter la base de donnée", command=QuitDatabase)
    QuitDatabaseButton.grid(column=0, row=0, sticky="w", padx=40)
    SearchBar = customtkinter.CTkEntry(TheFrame, placeholder_text="Recherche", width=200)
    SearchBar.grid(column=0, row=0, sticky="e", padx=300)
    DecryptAndUpdate(Key, TheFrame)
    SearchBar.bind("<KeyPress>", lambda e: SearchLogin(e, Key, TheFrame))

def SearchLogin(event, DecryptKey, TheFrame):
    print(event.keysym)
    global allFrames
    for Widget in allFrames:
        Widget.newFrame.destroy()
    allFrames.clear()
    EntryText = event.widget.get()
    print(event.keycode)
    EntryText = EntryText[:-1] if event.keysym == "BackSpace" else EntryText + event.char
    print(EntryText)
    for element in allLogins[2:]:
        if EntryText in element.Identifier.decode() or EntryText in element.Username.decode():
            allFrames.append(LoginElement(element.Identifier, element.Password, element.Username, DecryptKey, TheFrame))

class Login :
    def __init__(self, Id, Pswd, Username):
        self.Identifier = Id
        self.Username = Username
        self.Password = Pswd

class LoginElement:
    def __init__(self, Username, PswdText, IdText, Key, TheFrame):
            self.HiddenPassword = '*'*len(PswdText.decode())
            self.newFrame = customtkinter.CTkFrame(master=TheFrame, height=130)
            self.newFrame.grid(row=len(allFrames) + 1, column=0, padx=50, pady=20, sticky="ew")
            self.newFrame.columnconfigure(0, weight=1)
            self.idLabel = customtkinter.CTkLabel(master=self.newFrame, text="Mot de passe de " + IdText.decode(), font=(tuple, 20))
            self.idLabel.grid(row=0, column=0, padx=50, pady=10, sticky="w")
            self.deleteButton = customtkinter.CTkButton(master=self.newFrame, text="Supprimer le login", command= lambda: DeleteLogin(len(allFrames), Key))
            self.deleteButton.grid(row=0, column=0, padx=50, pady=10, sticky="e")
            self.userLabel = customtkinter.CTkLabel(master=self.newFrame, text="Identifiant: " + Username.decode())
            self.userLabel.grid(row=1, column=0, padx=50, pady=10, sticky="w")
            self.CopyUserButton = customtkinter.CTkButton(master=self.newFrame, text="Copier l'identifiant", command= lambda: pyperclip.copy(Username.decode()))
            self.CopyUserButton.grid(row=1, column=0, padx=50, pady=10, sticky="e")
            self.pswdLabel = customtkinter.CTkLabel(master=self.newFrame, text="Mot de passe: " + self.HiddenPassword)
            self.pswdLabel.grid(row=2, column=0, padx=50, pady=10, sticky="w")
            self.CopyButton = customtkinter.CTkButton(master=self.newFrame, text="Copier le mot de passe", command= lambda: pyperclip.copy(PswdText.decode()))
            self.CopyButton.grid(row=2, column=0, padx=50, pady=10, sticky="e")
            self.ShowButton = customtkinter.CTkButton(master=self.newFrame, text="Montrer/cacher le mot de passe", command= lambda: ManageHiddenPassword(PswdText.decode(), self.pswdLabel))
            self.ShowButton.grid(row=2, column=0, padx=200, pady=10, sticky="e")

def ManageHiddenPassword(Password, Label):
    if(Label.cget("text") == "Mot de passe: " + Password):
        Label.configure(text="Mot de passe: " + '*'*len(Password))
    else:
        Label.configure(text="Mot de passe: " + Password)

def DeleteLogin(LoginNumberToDelete, Key):
    dialog = customtkinter.CTkInputDialog(text="Tapez 'oui' si vous voulez supprimer le login", title="Supprimer le login")
    if dialog.get_input() == "oui":
        allLogins.pop(LoginNumberToDelete)
        Save(Key)

def AddLogin(NewIdentifier, NewUsername, NewPassword, myKey) :
    if allLogins[0] != None and allLogins[1] != None and NewIdentifier != None and NewUsername != None and NewPassword != None:
        newLogin = Login(NewIdentifier.encode(), NewPassword.encode(), NewUsername.encode())
        allLogins.append(newLogin)
        Save(myKey)
    else:
        print("There is no masterkey!")

def AddMasterKey(Password):
    if Password != None:
        encrypter = hashlib.sha256()
        encrypter.update(Password.encode("utf-8"))
        allLogins[0] = Login("Master key", encrypter.digest(), "Masterkey")
        encrypter1 = hashlib.sha1()
        encrypter1.update(Password.encode("utf-8"))
        DecryptKey = encrypter1.digest()[:16]
        Save(DecryptKey)

def Save(EnteredKey):
    file = open(Path, 'wb')
    cipher = AES.new(EnteredKey, AES.MODE_CBC)
    allLogins[1] = Login("IV", cipher.iv, "Initialisation vector")
    for login in allLogins[2:]:
        login.Password = cipher.encrypt(pad(login.Password, AES.block_size))
        login.Identifier = cipher.encrypt(pad(login.Identifier, AES.block_size))
        login.Username = cipher.encrypt(pad(login.Username, AES.block_size))

    pickle.dump(allLogins, file)
    file.close()
    MainUI(EnteredKey)


def CheckMasterKey(EnteredPass) :
    encrypter = hashlib.sha256()
    encrypter.update(EnteredPass.encode("utf-8"))
    if(encrypter.digest() == allLogins[0].Password):
        encrypter1 = hashlib.sha1()
        encrypter1.update(EnteredPass.encode("utf-8"))
        DecryptKey = encrypter1.digest()[:16]
        MainUI(DecryptKey)

def DecryptAndUpdate(DecryptKey, TheFrame):
    cipher = AES.new(DecryptKey, AES.MODE_CBC, allLogins[1].Password)
    allFrames.clear()
    for login in allLogins[2:]:
        login.Password = unpad(cipher.decrypt(login.Password), AES.block_size)
        login.Identifier = unpad(cipher.decrypt(login.Identifier), AES.block_size)
        login.Username = unpad(cipher.decrypt(login.Username), AES.block_size)
        allFrames.append(LoginElement(login.Username, login.Password, login.Identifier, DecryptKey, TheFrame))

def QuitDatabase():
    global allLogins
    allLogins = [None, None]
    global allFrames
    allFrames = []
    global IsInManager
    IsInManager = False
    Start()

timer = None
def reset_timer(event=None):
    global timer
    if timer is not None:
        root.after_cancel(timer)
    if IsInManager:
        timer = root.after(300000, QuitDatabase)

root = customtkinter.CTk()
Start()

root.mainloop()