import tkinter as tk
from tkinter import ttk
import random

class Combat:
    def __init__(self, name):
        self.name = name
        self.char = [] 
        self.tipoAcao = 0
        self.ofenBonus = 0
        self.defBonus = 0
        self.distancia = 0
        self.movBase = 50
        self.moveTurno = 10
        self.porcenTurno = 0
        self.d100 = 0
        self.valorDado = 0
        self.rolagem = 0
        self.hpMod = 0
        self.exaustaoTotal = 0
        self.exaustaoCorrente = 0
        self.bonusTurno = 0
        self.porcentagem = 0
        self.exauMod = 0
        self.ataqueSurpresa = 0
        self.posicaoVant = 0
        self.flanqueando = 0
        self.backstab = 0
        self.modPos = 0
        self.caido = 0
        self.atordoado = 0
        self.valorSoma = 0
        self.resultado = ''


    #def movimentacao(self):
    def movimentacao(self):
        self.porcenTurno += (self.moveTurno * 100) / self.movBase
        print(self.porcenTurno)

    # Função do D100, configurando o dado para abrir no acerto, ou erro crítico
    def dadoAberto(self): 

        self.d100 = random.randint(1, 100)
        
        self.valorDado = self.d100
        
        # Abertura do Acerto
        if self.valorDado > 95:
            for loop in range(10):
                self.d100 = 0
                self.d100 = random.randint(1, 100)
                self.valorDado += self.d100
                                
                if self.d100 <= 95:
                    break
                    

        # Abertura do Erro
        elif self.valorDado < 6:
            for loop in range(10):
                self.d100 = 0
                self.d100 = random.randint(1, 100)
                self.valorDado -= self.d100

                if self.d100 <= 95:
                    break

    #Função para calcular os mods que correlacionam HP e dano sofrido
    def modDanoSofrido(self):
        hpTotal = int(eHpTotal.get())
        hpCorrente = int(eHpCorrente.get())

        soma = hpTotal - hpCorrente
        
        
        if soma <= hpTotal / 4:
            self.hpMod = 0
        elif soma > hpTotal / 4 and soma <= hpTotal / 2:
            self.hpMod = -10
        elif soma > hpTotal / 2 and soma <= hpTotal / 1.33:
           self.hpMod = -20
        else:
            self.hpMod = -30

    #Função sobre Pontos de Exasutão
    def modCalculoExaustao(self):
        exaustaoTotal = int(self.exaustaoTotal.get())
        exaustaoCorrente = int(self.exaustaoCorrente.get())

        somaExau = exaustaoTotal - exaustaoCorrente

        if somaExau <= exaustaoTotal / 4:
            self.exauMod = 0
        elif somaExau > exaustaoTotal / 4 and somaExau <= exaustaoTotal / 2:
            self.exauMod = -5       
        elif somaExau > exaustaoTotal / 2 and somaExau <= exaustaoTotal / 1.33:
            self.exauMod = -15
        elif somaExau > exaustaoTotal / 1.33 and somaExau <= exaustaoTotal / 1.11:
            self.exauMod = -30
        elif somaExau > exaustaoTotal / 1.11 and somaExau <= exaustaoTotal / 1.01:
            self.exauMod = -60
        else:
            self.exauMod = -100  

    #Funçaõ que pega as entradas e aplica modificadores de Posição e Condição
    def modPosicaoCondicao(self):

        if (self.posicaoVant.get() == 1):
            self.modPos += 20
        if (self.ataqueSurpresa.get() == 1):
            self.modPos += 20
        if (self.flanqueando.get() == 1):
            self.modPos += 15
        if (self.backstab.get() == 1):
            self.modPos += 20
        if (self.atordoado.get() == 1):
            self.modPos += 20
        if (self.caido.get() == 1):
            self.modPos += 50

    def calcResultado(self):

        self.dadoAberto()
        self.modDanoSofrido()
        self.modCalculoExaustao()
        self.modPosicaoCondicao()

        self.valorSoma = self.valorDado + self.hpMod + self.exauMod + self.modPos - int(self.distancia.get()) + int(self.ofenBonus.get()) - int(self.defBonus.get())
        + int(self.bonusTurno.get()) - int(self.porcentagem.get())
        self.resultado = 'O resultado foi: ' +str(self.valorSoma)
        lResultado.configure(text=self.resultado)

        print('valorDado: ' +str(self.valorDado))
        print('hpMod: ' +str(self.hpMod))
        print('exauMod: ' +str(self.exauMod))
        print('modPos: ' +str(self.modPos))
        print('distancia: ' +str(self.distancia.get()))
        print('ofenBonus: ' +str(self.ofenBonus.get()))
        print('defBonus: ' +str(self.defBonus.get()))
        print('bonusTurno: ' +str(self.bonusTurno.get()))
        print('porcentagem: ' +str(self.porcentagem.get()))
        print('mod Condição/Posição: ' +str(self.modPos))
        

obj = Combat("name")

obj.movimentacao()

#janela
janela = tk.Tk()
janela.title("Rolemaster")
janela.geometry("490x550")
janela.resizable(False, False)


#logo
logo = tk.PhotoImage(file='logoCombat.png')
lLogo = ttk.Label(janela, image=logo)
lLogo.grid(column=0, row=0)

janela.grid_rowconfigure(25, weight=1)
janela.grid_columnconfigure(3, weight=1)


#Botão
botao = ttk.Button(janela, text='Rolar', command=obj.calcResultado)
botao.grid(column=1, row=6)


#Resultado
LFResultado = ttk.LabelFrame(janela, text="Resultados", padding=10)
LFResultado.grid(row=20, column=0, rowspan=10, columnspan=6, sticky='nsew', padx=10, pady=10)

lResultado = ttk.Label(LFResultado, text=obj.resultado, font=('Arial Bold', 12), anchor='center', justify='center')
lResultado.grid(column=0, row=0, sticky='nsew')

LFResultado.columnconfigure(0, weight=1)
LFResultado.rowconfigure(0, weight=1)



#Resultado do Dado


### Modificadores ###
lFModificadores = ttk.LabelFrame(janela, text='Entradas', padding=10)
lFModificadores.grid(column=0, row=1, padx=10, pady=10, rowspan=6)

#Offensive Bonus
lOfenBonus = ttk.Label(lFModificadores, text='Bônus Ofensivo', font=('arial bold', 10))
lOfenBonus.grid(column=0, row=1, padx=5)

eOfenBonus = tk.IntVar()
eOfenBonus = ttk.Entry(lFModificadores, width=5)
eOfenBonus.grid(column=1, row=1)
eOfenBonus.insert(0, 0)
obj.ofenBonus = eOfenBonus

#Defensive Bonus
lDefBonus = ttk.Label(lFModificadores, text='Bônus Defensivo Inimigo', font=('arial bold', 10))
lDefBonus.grid(column=0, row=2, padx=5)

eDefBonus = tk.IntVar()
eDefBonus = ttk.Entry(lFModificadores, width=5)
eDefBonus.grid(column=1, row=2)
eDefBonus.insert(0, 0)
obj.defBonus = eDefBonus

#Distancia até o Alvo
lDistanciaAlvo = ttk.Label(lFModificadores, text='Modificador de Distância', font=('arial bold', 10))
lDistanciaAlvo.grid(column=0, row=3, padx=5)

eDistanciaAlvo = tk.IntVar()
eDistanciaAlvo = ttk.Entry(lFModificadores, width=5)
eDistanciaAlvo.grid(column=1, row=3)
eDistanciaAlvo.insert(0,0)
obj.distancia = eDistanciaAlvo

#HP
lHpTotal = ttk.Label(lFModificadores, text='HP Total', font=('arial bold', 10))
lHpTotal.grid(column=0, row=4, padx=5)

lHpCorrente = ttk.Label(lFModificadores, text='HP Corrente', font=('arial bold', 10))
lHpCorrente.grid(column=0, row=5, padx=5)

eHpTotal = tk.IntVar()
eHpTotal = ttk.Entry(lFModificadores, width=5)
eHpTotal.grid(column=1, row=4)
eHpTotal.insert(0,0)

eHpCorrente = tk.IntVar()
eHpCorrente = ttk.Entry(lFModificadores, width=5)
eHpCorrente.grid(column=1, row=5)
eHpCorrente.insert(0,0)

#Exaustao
lExaustaoTotal = ttk.Label(lFModificadores, text='Exaustão Total', font=('arial bold', 10))
lExaustaoTotal.grid(column=0, row=6, padx=5)

lExaustaoCorrente = ttk.Label(lFModificadores, text='Exaustão Corrente', font=('arial bold', 10))
lExaustaoCorrente.grid(column=0, row=7, padx=5)

eExasutaoTotal = tk.IntVar()
eExasutaoTotal = ttk.Entry(lFModificadores, width=5)
eExasutaoTotal.grid(column=1, row=6)
eExasutaoTotal.insert(0,0)
obj.exaustaoTotal = eExasutaoTotal

eExasutaoCorrente = tk.IntVar()
eExasutaoCorrente = ttk.Entry(lFModificadores, width=5)
eExasutaoCorrente.grid(column=1, row=7)
eExasutaoCorrente.insert(0,0)
obj.exaustaoCorrente = eExasutaoCorrente

#Bonus pelo Turno
lBonusTurno = ttk.Label(lFModificadores, text='Modificador de Turno', font=('arial bold', 10))
lBonusTurno.grid(column=0, row=8, padx=5)

eBonusTurno = tk.IntVar()
eBonusTurno = ttk.Entry(lFModificadores, width=5)
eBonusTurno.grid(column=1, row=8)
eBonusTurno.insert(0,0)
obj.bonusTurno = eBonusTurno

#Porcentagem a menos usada para atacar
lPorcentagem = ttk.Label(lFModificadores, text='Modificador de Porcentagem', font=('arial bold', 10))
lPorcentagem.grid(column=0, row=9, padx=5)

ePorcentagem = tk.IntVar()
ePorcentagem = ttk.Entry(lFModificadores, width=5)
ePorcentagem.grid(column=1, row=9)
ePorcentagem.insert(0,0)
obj.porcentagem = ePorcentagem




### Posição ###
lFPosicao = ttk.LabelFrame(janela, text='Posição', padding=10)
lFPosicao.grid(column=1, row=0, rowspan=6, sticky='n')

obj.ataqueSurpresa = tk.IntVar()
cAtaqueSurpresa = ttk.Checkbutton(lFPosicao, text='Ataque Surpresa', var=obj.ataqueSurpresa, onvalue=1)
cAtaqueSurpresa.grid(column=1, row=5)

obj.posicaoVant = tk.IntVar()
cPosicaoVant = ttk.Checkbutton(lFPosicao, text='Posição Vantajosa', var=obj.posicaoVant, onvalue=1)
cPosicaoVant.grid(column=1, row=6)

lFTipoAtaque = ttk.LabelFrame(lFPosicao, text='Tipo de Ataque', padding=10)
lFTipoAtaque.grid(column=1, row=1, rowspan=2)

obj.flanqueando = tk.IntVar()
cAtaqueFlank = ttk.Checkbutton(lFTipoAtaque, text='Flanqueando', var=obj.flanqueando, onvalue=1)
cAtaqueFlank.grid(column=1, row=3)

obj.backstab = tk.IntVar()
cBackStab = ttk.Checkbutton(lFTipoAtaque, text='Backstab', var=obj.backstab, onvalue=1)
cBackStab.grid(column=1, row=4)




### Condição do Alvo ###
lFCondicaoAlvo = ttk.LabelFrame(janela, text='Condição do Alvo', padding=10)
lFCondicaoAlvo.grid(column=1, row=3, rowspan=2, sticky='n')

obj.atordoado = tk.IntVar()
cAtordoado = ttk.Checkbutton(lFCondicaoAlvo, text='Atordoado', var=obj.atordoado, onvalue=1)
cAtordoado.grid(column=2, row=2)

obj.caido = tk.IntVar()
cCaido = ttk.Checkbutton(lFCondicaoAlvo, text='Caído', var=obj.caido, onvalue=1)
cCaido.grid(column=2, row=3)



janela.mainloop()





