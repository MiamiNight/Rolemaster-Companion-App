import tkinter as tk
from tkinter import ttk
import random

class Combat:
    def __init__(self, name):
        self.name = name
        self.valorIniciativa = 0
        self.faseDeAcao = 0
        self.contagemComb = 0
        self.contagemC = 0
        self.combatente = []
        self.combatenteNomes = []
        self.entries = []
        self.meiaVida = []
        self.supreso = []
        self.fase = []
        self.quickness = []
        self.iniciativa_frame = None
        self.combatente_frame = None

    def iniciativa(self):
        primeiroD10 = random.randint(1, 10)
        segundoD10 = random.randint(1, 10)
        return primeiroD10 + segundoD10

    def contagemCombatentes(self):
               
        lCombatentes = ttk.Label(janela, text='Quantos são os combatentes?', font=('Arial Bold', 10))
        lCombatentes.grid(column=0, row=1, padx=10)

        self.contagemC = tk.IntVar()
        self.contagemComb = ttk.Entry(janela, textvariable=self.contagemC, width=2)
        self.contagemComb.grid(column=0, row=2, padx=10)

        bGerarCombatentes = ttk.Button(janela, text="Gerar Combatentes", command=obj.gerarCombatentes, width=15)
        bGerarCombatentes.grid(column=0, row=3, padx=10)

    
         

    def rolarIniciativa(self):

        # Destroy previous initiative frame if it exists
        if self.iniciativa_frame is not None:
            self.iniciativa_frame.destroy()

        self.iniciativa_frame = ttk.LabelFrame(janela, text='Fila', padding=10, )
        self.iniciativa_frame.grid(column=0, row=7, sticky='nsew', padx=10, pady=10)

        lFSnap = ttk.Label(self.iniciativa_frame, text='Fase Snap Action:', padding=10, anchor='center', justify='center')
        lFSnap.grid(column=0, row=0)

        lFNormal = ttk.Label(self.iniciativa_frame, text='Fase Normal Action:', padding=10, anchor='center', justify='center')
        lFNormal.grid(column=1, row=0)

        lFDeliberate = ttk.Label(self.iniciativa_frame, text='Fase Deliberate Action:', padding=10, anchor='center', justify='center')
        lFDeliberate.grid(column=2, row=0)

        self.iniciativa_frame.columnconfigure(0, weight=1)
        self.iniciativa_frame.columnconfigure(1, weight=1)
        self.iniciativa_frame.columnconfigure(2, weight=1)

        # Row counters
        snap_row = 1
        normal_row = 1
        deliberate_row = 1

        combat_data = []

        for x in range(int(self.contagemC.get())):
            roll = self.iniciativa()
            roll += self.meiaVida[x].get() + self.supreso[x].get() + int(self.quickness[x].get())
            nome = self.entries[x].get() or self.combatente[x].cget("text")
            fase = self.fase[x].get()
            combat_data.append((roll, nome, fase))

        # Sort by initiative descending
        combat_data = sorted(combat_data, key=lambda item: item[0], reverse=True)

        # Display combatants in their respective action phase
        for _, nome, fase in combat_data:
            if fase == 'Snap Action':
                label = ttk.Label(self.iniciativa_frame, text=nome, font=("Arial Bold", 10), anchor='center', justify='center')
                label.grid(column=0, row=snap_row, padx=10, sticky="nsew")
                snap_row += 1
            elif fase == 'Normal Action':
                label = ttk.Label(self.iniciativa_frame, text=nome, font=("Arial Bold", 10), anchor='center', justify='center')
                label.grid(column=1, row=normal_row, padx=10, sticky="nsew")
                normal_row += 1
            else:
                label = ttk.Label(self.iniciativa_frame, text=nome, font=("Arial Bold", 10), anchor='center', justify='center')
                label.grid(column=2, row=deliberate_row, padx=10, sticky="nsew")
                deliberate_row += 1

    
    def gerarCombatentes(self):

        # Destroy previous initiative frame if it exists
        if self.combatente_frame is not None:
            self.combatente_frame.destroy()

        #Combatentes
        self.combatente_frame = ttk.LabelFrame(janela, text='Combatentes', padding=10)
        self.combatente_frame.grid(column=0, row=4, padx=10, pady=10)

        lNome = ttk.Label(self.combatente_frame, text='Nome', font=('Arial Bold', 10))
        lNome.grid(column=1, row=1, padx=10)
        
        lModificador = ttk.Label(self.combatente_frame, text='Modificador', font=('Arial Bold', 10))
        lModificador.grid(column=2, row=1, padx=10)

        lSurpreso = ttk.Label(self.combatente_frame, text='Surpreso', font=('Arial Bold', 10))
        lSurpreso.grid(column=3, row=1, padx=10)

        lFaseDeAcao = ttk.Label(self.combatente_frame, text='Fase de Ação', font=('Arial Bold', 10))
        lFaseDeAcao.grid(column=4, row=1, padx=10)

        lQuickness = ttk.Label(self.combatente_frame, text="Quickness Bônus", font=('Arial Bold', 10))
        lQuickness.grid(column=5, row=1, padx=10)

        for i in range(int(self.contagemComb.get())):
            nomeDoCombatente = 'Combatente ' + str(i)
            
            label = ttk.Label(self.combatente_frame, text=nomeDoCombatente, font=("Arial Bold", 10))
            label.grid(column=0, row=2+i, padx=10)
            self.combatente.append(label)
            
            entry = ttk.Entry(self.combatente_frame, width=10)
            entry.grid(column=1, row=2+i)
            self.entries.append(entry)
            
            meiaVidaVar = tk.IntVar()
            checkb = ttk.Checkbutton(self.combatente_frame, text='Meia Vida', variable=meiaVidaVar, onvalue=1)
            checkb.grid(column=2, row=2+i)
            self.meiaVida.append(meiaVidaVar) 
            
            supresoVar = tk.IntVar()
            checkb2 = ttk.Checkbutton(self.combatente_frame, text='Surpreso', variable=supresoVar, onvalue=1)
            checkb2.grid(column=3, row=2+i)
            self.supreso.append(supresoVar)

            tipoTeste = ttk.Combobox(self.combatente_frame)
            tipoTeste['values']= ('Snap Action', 'Normal Action', 'Deliberate Action')
            tipoTeste.grid(column=4, row=2+i)
            tipoTeste.current(0)
            self.fase.append(tipoTeste)

            quickness = ttk.Entry(self.combatente_frame, width=10)
            quickness.grid(column=5, row=2+i)
            self.quickness.append(quickness)

        self.combatenteIni = [0 for _ in range(int(self.contagemComb.get()))]
    
        #Botão Iniciativa
        botaoIniciativa = ttk.Button(janela, text='Rolar Iniciativa', command=self.rolarIniciativa, padding=5)
        botaoIniciativa.grid(column=0, row=5)
        


            

obj = Combat("name")

#janela
janela = tk.Tk()
janela.title("Rolemaster")
janela.geometry("700x700")
janela.resizable(True, True)
janela.geometry("")

#logo
logo = tk.PhotoImage(file='RolemasterQueue.png')
lLogo = ttk.Label(janela, image=logo)
lLogo.grid(column=0, row=0, padx=200)

janela.grid_rowconfigure(25, weight=1)
janela.grid_columnconfigure(3, weight=1)

obj.contagemCombatentes()






janela.mainloop()