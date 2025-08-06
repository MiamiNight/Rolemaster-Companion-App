import tkinter as tk
from tkinter import ttk
import random

class Combat:
    def __init__(self, name):
        self.name = name
        self.pace = 0
        self.bMR = 0
        self.distanciaMove = 0
        self.porcentagem = 0
        self.temperatura = 0
        self.terreno = 0
        self.modFer = 0
        self.descanco = 0
        self.condicao = 0
        self.porcenRestante = 0
        self.resultado = ''
        self.exaustao = 0
        self.porcentagemMovimento = 0

    def exaustaoTotal(self):
        self.exaustao = 0.000
        self.porcentagem = 0
        self.distanciaMove = 0

       
        self.distanciaMove = (self.porcentagemMovimento.get() / 100) * self.bMR.get()

        #Exaustão Sob Ações
        if self.condicao.get() == 1: #Ataque Corpo-a-Corpo
            self.porcentagem += 60
            self.exaustao += 0.5
        elif self.condicao.get() == 2: #Ataque a Distância
            self.porcentagem += 30
            self.exaustao += 0.16
        elif self.condicao.get() == 3: #Concentração
            self.porcentagem += 50
            self.exaustao += 0.16

        #Ritimo
        if self.pace.get() == 0:
            self.exaustao += 0.016
        elif self.pace.get() == 1:
            self.distanciaMove *= 1.5
            self.exaustao += 0.033
        elif self.pace.get() == 2:
            self.distanciaMove *= 2
            self.exaustao += 0.083
        elif self.pace.get() == 3:
            self.distanciaMove *= 3
            self.exaustao += 2
        elif self.pace.get() == 4:
            self.distanciaMove *= 4
            self.exaustao += 6
        elif self.pace.get() == 5:
            self.distanciaMove *= 5
            self.exaustao += 50

        #Temperatura
        if self.temperatura.get() == 1: #acima de 100F
            self.exaustao *= 2
        elif self.temperatura.get() == 2: #acima de 120F
            self.exaustao *= 4
        elif self.temperatura.get() == 3: #acima de 130F
            self.exaustao *= 8
        elif self.temperatura.get() == 4: #abaixo de 20F
            self.exaustao *= 2
        elif self.temperatura.get() == 5: #abaixo de -10F
            self.exaustao *= 3
        elif self.temperatura.get() == 6: #abaixo de -30F
            self.exaustao *= 5
        elif self.temperatura.get() == 7: #abaixo de -50F
            self.exaustao *= 8

        #Terreno
        if self.terreno.get() == 1: #Rough
            self.exaustao *= 2 
        elif self.terreno.get() == 2: #Mountainous
            self.exaustao *= 3
        elif self.terreno.get() == 3: #Sand
            self.exaustao *= 3
        elif self.terreno.get() == 4: #Bog
            self.exaustao *= 4
        
        #Moficadores de Exaustão relacionados a ferimento
        if self.modFer.get() == 1: #acima de 25%
            self.exaustao *= 2 
        elif self.modFer.get() == 2: #acima de 50%
            self.exaustao *= 4
        
        #Modificadores de Descanço
        if self.descanco.get() == 1: #mais de 10 horas sem dormir
            self.exaustao *= 2 
        elif self.descanco.get() == 2: #mais de 15 horas sem dormir
            self.exaustao *= 4
        
        self.porcentagem += self.porcenRestante.get() + self.porcentagemMovimento.get()
        
    def resultadoTotal(self):
        self.exaustaoTotal()
        self.resultado = 'Porcentagem: ' +str(self.porcentagem) + '%' + '\nDistancia Percorida: ' + str(self.distanciaMove) + 'ft' '\nExaustão: ' +str(self.exaustao)
        lResultado.configure(text=self.resultado)
        


            
        

obj = Combat("name")



#janela
janela = tk.Tk()
janela.title("Rolemaster")
janela.geometry("677x700")
janela.resizable(True, True)


#logo
logo = tk.PhotoImage(file='logoExhaustion.png')
lLogo = ttk.Label(janela, image=logo)
lLogo.grid(column=0, row=0, columnspan=2, padx=10)

janela.grid_rowconfigure(25, weight=1)
janela.grid_columnconfigure(3, weight=1)

#Botão
botao = ttk.Button(janela, text='Gerar Porcentagem/Exaustão', command=obj.resultadoTotal)
botao.grid(column=0, row=3, ipady=5, sticky='n')


#Resultado
LFResultado = ttk.LabelFrame(janela, text="Resultados")
LFResultado.grid(row=20, column=0, rowspan=10, columnspan=3, sticky='nsew', padx=10, pady=10)

lResultado = ttk.Label(LFResultado, text=obj.resultado, font=('Arial Bold', 12), anchor='center', justify='center')
lResultado.grid(column=0, row=0, sticky='nsew')

LFResultado.columnconfigure(0, weight=1)
LFResultado.rowconfigure(0, weight=1)



### Label Frames ###

#Movimentação
lFMovimentacao = ttk.LabelFrame(janela, text='Ações e Movimentação', padding=10)
lFMovimentacao.grid(column=0, row=1, columnspan=2)


lBMR = ttk.Label(lFMovimentacao, text='Taxa Base de Movimento', font=('Arial Bold', 10))
lBMR.grid(column=0, row=0)

obj.bMR = tk.IntVar(value=1)
eBMR = ttk.Entry(lFMovimentacao, textvariable=obj.bMR, width=5)
eBMR.grid(column=1, row=0)


lPorcenMov = ttk.Label(lFMovimentacao, text='Porcentagem de Movimentação', font=('Arial Bold', 10))
lPorcenMov.grid(column=0, row=1)

obj.porcentagemMovimento = tk.IntVar(value=1)
ePorcenMov = ttk.Entry(lFMovimentacao,textvariable=obj.porcentagemMovimento, width=5)
ePorcenMov.grid(column=1, row=1, padx=5)


lPorceRestante = ttk.Label(lFMovimentacao, text='Porcentagem Restante', font=('Arial Bold', 10))
lPorceRestante.grid(column=0, row=2)

obj.porcenRestante = tk.IntVar()
eporcenRestante = ttk.Entry(lFMovimentacao, textvariable=obj.porcenRestante, width=5)
eporcenRestante.grid(column=1, row=2)



#Exaustão sob Ações
lFExauAcao = ttk.LabelFrame(janela, text='Exaustão Sob Ações', padding=10)
lFExauAcao.grid(column=0, row=2, sticky='n')

obj.condicao = tk.IntVar()
rAtaqueCaC = ttk.Radiobutton(lFExauAcao, text='Desconsiderável', var=obj.condicao, value=0)
rAtaqueCaC.grid(column=0, row=2)

rAtaqueCaC = ttk.Radiobutton(lFExauAcao, text='Ataque Corpo-a-Corpo', var=obj.condicao, value=1)
rAtaqueCaC.grid(column=0, row=3)

cMissile = ttk.Radiobutton(lFExauAcao, text='Ataque de Longa Distância', var=obj.condicao, value=2)
cMissile.grid(column=0, row=4)

cConcetracao = ttk.Radiobutton(lFExauAcao, text='Concentração', var=obj.condicao, value=3)
cConcetracao.grid(column=0, row=5)



#Ritimo
lFPace = ttk.LabelFrame(janela, text='Ritimo de Movimento', padding=30)
lFPace.grid(column=1, row=2, rowspan=2)

obj.pace = tk.IntVar()
rWalk = ttk.Radiobutton(lFPace, text='Walk', var=obj.pace, value=0)
rWalk.grid(column=0, row=0)

rFastWalk = ttk.Radiobutton(lFPace, text='Fast Walk', var=obj.pace, value=1)
rFastWalk.grid(column=0, row=1)

rRun = ttk.Radiobutton(lFPace, text='Run', var=obj.pace, value=2)
rRun.grid(column=0, row=2)

rSprint = ttk.Radiobutton(lFPace, text='Sprint', var=obj.pace, value=3)
rSprint.grid(column=0, row=3)

rFastSprint = ttk.Radiobutton(lFPace, text='Fast Sprint', var=obj.pace, value=4)
rFastSprint.grid(column=0, row=4)

rDash = ttk.Radiobutton(lFPace, text='Dash', var=obj.pace, value=5)
rDash.grid(column=0, row=5)


#Modificadores de Exaustão
lFModExaustao = ttk.LabelFrame(janela, text='Modificadores Exaustao', padding=10)
lFModExaustao.grid(column=2, row=0, rowspan=5)


#Temperatura
lFTemperatura = ttk.LabelFrame(lFModExaustao, text='Temperatura', padding=10)
lFTemperatura.grid(column=0, row=0)

obj.temperatura = tk.IntVar()
rTemperaturaN = ttk.Radiobutton(lFTemperatura, text='Normal', var=obj.temperatura, value=0)
rTemperaturaN.grid(column=0, row=0)

rTemperatura100 = ttk.Radiobutton(lFTemperatura, text='Temp. acima de 100°F', var=obj.temperatura, value=1)
rTemperatura100.grid(column=0, row=1)

rTemperatura120 = ttk.Radiobutton(lFTemperatura, text='Temp. acima de 120°F', var=obj.temperatura, value=2)
rTemperatura120.grid(column=0, row=2)

rTemperatura130 = ttk.Radiobutton(lFTemperatura, text='Temp. acima de 130°F', var=obj.temperatura, value=3)
rTemperatura130.grid(column=0, row=3)

rTemperatura20 = ttk.Radiobutton(lFTemperatura, text='Temp. abaixo de 20°F', var=obj.temperatura, value=4)
rTemperatura20.grid(column=0, row=4)

rTemperatura10 = ttk.Radiobutton(lFTemperatura, text='Temp. abaixo de 10°F', var=obj.temperatura, value=5)
rTemperatura10.grid(column=0, row=5)

rTemperatura30 = ttk.Radiobutton(lFTemperatura, text='Temp. abaixo de 30°F', var=obj.temperatura, value=6)
rTemperatura30.grid(column=0, row=6)

rTemperatura50 = ttk.Radiobutton(lFTemperatura, text='Temp. abaixo de 50°F', var=obj.temperatura, value=7)
rTemperatura50.grid(column=0, row=7)

#Terreno
lFTerreno = ttk.LabelFrame(lFModExaustao, text='Terreno', padding=10)
lFTerreno.grid(column=0, row=1)

obj.terreno = tk.IntVar()
rTNormal = ttk.Radiobutton(lFTerreno, text='Normal', var=obj.terreno, value=0)
rTNormal.grid(column=0, row=0)

rTRough = ttk.Radiobutton(lFTerreno, text='Terreno Difícil', var=obj.terreno, value=1)
rTRough.grid(column=0, row=1)

rTMountainous = ttk.Radiobutton(lFTerreno, text='Terreno Montanhoso', var=obj.terreno, value=2)
rTMountainous.grid(column=0, row=2)

rTSand = ttk.Radiobutton(lFTerreno, text='Terreno Arenoso', var=obj.terreno, value=3)
rTSand.grid(column=0, row=3)

rTBog = ttk.Radiobutton(lFTerreno, text='Terreno Pântanoso', var=obj.terreno, value=4)
rTBog.grid(column=0, row=4)


#Modificadores de Ferimentos
lFModFer = ttk.LabelFrame(lFModExaustao, text='Modificadores de Ferimento', padding=10)
lFModFer.grid(column=0, row=3)

obj.modFer = tk.IntVar()
rFerNormal = ttk.Radiobutton(lFModFer, text='Ferimentos abaixo de 25%', var=obj.modFer, value=0)
rFerNormal.grid(column=0, row=0)

rFer25 = ttk.Radiobutton(lFModFer, text='Ferimentos acima de 25%', var=obj.modFer, value=1)
rFer25.grid(column=0, row=1)

rFer50 = ttk.Radiobutton(lFModFer, text='Ferimentos acima de 50%', var=obj.modFer, value=2)
rFer50.grid(column=0, row=2)


#Modificadores de Descanço
lFDescaco = ttk.LabelFrame(lFModExaustao, text='Modificadores de Descanço', padding=10)
lFDescaco.grid(column=0, row=3)

obj.descanco = tk.IntVar()
rFerNormal = ttk.Radiobutton(lFDescaco, text='Descançado', var=obj.descanco, value=0)
rFerNormal.grid(column=0, row=0)

rFer25 = ttk.Radiobutton(lFDescaco, text='Mais de 10 horas sem dormir', var=obj.descanco, value=1)
rFer25.grid(column=0, row=1)

rFer50 = ttk.Radiobutton(lFDescaco, text='Mais de 15 horas sem dormir', var=obj.descanco, value=2)
rFer50.grid(column=0, row=2)


janela.mainloop()





