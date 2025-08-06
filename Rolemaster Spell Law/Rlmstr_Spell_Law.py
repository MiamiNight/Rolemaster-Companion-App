import tkinter as tk
from tkinter import ttk
import random

class SpellLaw:
    def __init__(self, master):
        self.master = master
        self.spellListBonus = 0
        self.clvltoSLvl = 0
        self.pPTotais = 0
        self.pPCorrente = 0
        self.tipoArm = ''
        self.mOV = ''
        self.mONV = ''
        self.mI = ''
        self.voz = ''
        self.maosLivres = ''
        self.tipoListaF = ''
        self.tipoDeSpell = ''
        self.elmo = ''
        self.tipoFeitico = 0
        self.spellcastingMod = 0
        self.reinoPoder = ''
        self.conjSnapA = 0
        self.d100 = 0
        self.rolagem = ''
        self.valorSoma = 0
    
    def dadoFechado(self):
        self.d100 = random.randint(1, 100)

        if self.d100 > 3: #D100 não modificado               
            self.rolagem = '''O valor do dado foi:  ''' +str(self.d100) + '\nFeitiço Conjurado'
            ldado.config(text=self.rolagem, font=('Arial Bold', 12), fg="black")
        else:
            self.rolagem = '''O valor do dado foi:  ''' +str(self.d100) + '\nFalha no Feitiço'
            ldado.config(text=self.rolagem, font=('Arial Bold', 12), fg="black")
        
    
    def dadoAberto(self): 

        #D100 Aberto
        self.d100 = random.randint(1, 100)
        
        self.valorDado = self.d100
        self.rolagem = '''O valor do dado foi:  ''' +str(self.d100)
        ldado.config(text=self.rolagem, font=('Arial Bold', 12), fg="black")
        
        # Abertura do Acerto
        if self.valorDado > 95:
            for loop in range(10):
                ldado.config(text=self.rolagem, font=('Arial Bold', 12))
                self.d100 = 0
                self.d100 = random.randint(1, 100)
                self.valorDado += self.d100
                self.rolagem = '''O DADO ABRIU!!! ACERTO CRÍTICO!!!
O resultado foi: ''' +str(self.valorDado)
                ldado.config(text=self.rolagem, fg="green")
                                
                if self.d100 <= 95:
                    break

        # Abertura do Erro
        elif self.valorDado < 6:
            for loop in range(10):
                self.d100 = 0
                self.d100 = random.randint(1, 100)
                self.valorDado -= self.d100
                self.rolagem = '''O DADO ABRIIU!!! ERRO CRÍTICO!!!
O resultado foi: ''' +str(self.valorDado)
                ldado.config(text=self.rolagem, fg="red")

                
                if self.d100 <= 95:
                    break


    def modificadores(self):
        self.spellcastingMod = 0

        #Moficadores vindo da diferença do Conjurador e Nivel de Feitiço
        if self.clvltoSLvl.get() > 8: #Diferença do Caster Level para Spell Level 9+
            if self.tipoFeitico.get() == 0:
                self.spellcastingMod += 15
            elif self.tipoFeitico.get() == 1:
                self.spellcastingMod += 5
            elif self.tipoFeitico.get() == 2:
                self.spellcastingMod += 10
            elif self.tipoFeitico.get() == 3:
                self.spellcastingMod += 15
            elif self.tipoFeitico.get() == 4:
                self.spellcastingMod += 20
            elif self.tipoFeitico.get() == 5:
                self.spellcastingMod += 25
            elif self.tipoFeitico.get() == 6:
                self.spellcastingMod += 30
            elif self.tipoFeitico.get() == 7:
                self.spellcastingMod += 35
        
        elif self.clvltoSLvl.get() > 5 and self.clvltoSLvl.get() < 9: #Diferença do Caster Level para Spell Level 6-8
            if self.tipoFeitico.get() == 0:
                self.spellcastingMod += 10
            elif self.tipoFeitico.get() == 1:
                self.spellcastingMod += 0
            elif self.tipoFeitico.get() == 2:
                self.spellcastingMod += 5
            elif self.tipoFeitico.get() == 3:
                self.spellcastingMod += 10
            elif self.tipoFeitico.get() == 4:
                self.spellcastingMod += 15
            elif self.tipoFeitico.get() == 5:
                self.spellcastingMod += 20
            elif self.tipoFeitico.get() == 6:
                self.spellcastingMod += 25
            elif self.tipoFeitico.get() == 7:
                self.spellcastingMod += 30
        
        elif self.clvltoSLvl.get() == 5: #Diferença do Caster Level para Spell Level 5
            if self.tipoFeitico.get() == 0:
                self.spellcastingMod += 5
            elif self.tipoFeitico.get() == 1:
                self.spellcastingMod -= 10
            elif self.tipoFeitico.get() == 2:
                self.spellcastingMod += 0
            elif self.tipoFeitico.get() == 3:
                self.spellcastingMod += 5
            elif self.tipoFeitico.get() == 4:
                self.spellcastingMod += 10
            elif self.tipoFeitico.get() == 5:
                self.spellcastingMod += 15
            elif self.tipoFeitico.get() == 6:
                self.spellcastingMod += 20
            elif self.tipoFeitico.get() == 7:
                self.spellcastingMod += 25
        
        elif self.clvltoSLvl.get() == 4: #Diferença do Caster Level para Spell Level 4
            if self.tipoFeitico.get() == 0:
                self.spellcastingMod += 5
            elif self.tipoFeitico.get() == 1:
                self.spellcastingMod -= 20
            elif self.tipoFeitico.get() == 2:
                self.spellcastingMod += 0
            elif self.tipoFeitico.get() == 3:
                self.spellcastingMod += 5
            elif self.tipoFeitico.get() == 4:
                self.spellcastingMod += 10
            elif self.tipoFeitico.get() == 5:
                self.spellcastingMod += 15
            elif self.tipoFeitico.get() == 6:
                self.spellcastingMod += 20
            elif self.tipoFeitico.get() == 7:
                self.spellcastingMod += 25
        
        elif self.clvltoSLvl.get() == 3: #Diferença do Caster Level para Spell Level 3
            if self.tipoFeitico.get() == 0:
                self.spellcastingMod += 5
            elif self.tipoFeitico.get() == 1:
                self.spellcastingMod -= 30
            elif self.tipoFeitico.get() == 2:
                self.spellcastingMod += 0
            elif self.tipoFeitico.get() == 3:
                self.spellcastingMod += 5
            elif self.tipoFeitico.get() == 4:
                self.spellcastingMod += 10
            elif self.tipoFeitico.get() == 5:
                self.spellcastingMod += 15
            elif self.tipoFeitico.get() == 6:
                self.spellcastingMod += 20
            elif self.tipoFeitico.get() == 7:
                self.spellcastingMod += 25
        
        elif self.clvltoSLvl.get() == 2: #Diferença do Caster Level para Spell Level 2
            if self.tipoFeitico.get() == 0:
                self.spellcastingMod += 0
            elif self.tipoFeitico.get() == 1:
                self.spellcastingMod -= 35
            elif self.tipoFeitico.get() == 2:
                self.spellcastingMod -= 10
            elif self.tipoFeitico.get() == 3:
                self.spellcastingMod += 0
            elif self.tipoFeitico.get() == 4:
                self.spellcastingMod += 5
            elif self.tipoFeitico.get() == 5:
                self.spellcastingMod += 10
            elif self.tipoFeitico.get() == 6:
                self.spellcastingMod += 15
            elif self.tipoFeitico.get() == 7:
                self.spellcastingMod += 20

        elif self.clvltoSLvl.get() == 1: #Diferença do Caster Level para Spell Level 1
            if self.tipoFeitico.get() == 0:
                self.spellcastingMod += 0
            elif self.tipoFeitico.get() == 1:
                self.spellcastingMod -= 45
            elif self.tipoFeitico.get() == 2:
                self.spellcastingMod -= 20
            elif self.tipoFeitico.get() == 3:
                self.spellcastingMod += 0
            elif self.tipoFeitico.get() == 4:
                self.spellcastingMod += 5
            elif self.tipoFeitico.get() == 5:
                self.spellcastingMod += 10
            elif self.tipoFeitico.get() == 6:
                self.spellcastingMod += 15
            elif self.tipoFeitico.get() == 7:
                self.spellcastingMod += 20
        
        elif self.clvltoSLvl.get() == 0: #Diferença do Caster Level para Spell Level 0
            if self.tipoFeitico.get() == 0:
                self.spellcastingMod += 0
            elif self.tipoFeitico.get() == 1:
                self.spellcastingMod -= 55
            elif self.tipoFeitico.get() == 2:
                self.spellcastingMod -= 30
            elif self.tipoFeitico.get() == 3:
                self.spellcastingMod += 0
            elif self.tipoFeitico.get() == 4:
                self.spellcastingMod += 5
            elif self.tipoFeitico.get() == 5:
                self.spellcastingMod += 10
            elif self.tipoFeitico.get() == 6:
                self.spellcastingMod += 15
            elif self.tipoFeitico.get() == 7:
                self.spellcastingMod += 20
        
        elif self.clvltoSLvl.get() == -1: #Diferença do Caster Level para Spell Level -1
            if self.tipoFeitico.get() == 0:
                self.spellcastingMod -= 30
            elif self.tipoFeitico.get() == 1:
                self.spellcastingMod -= 85
            elif self.tipoFeitico.get() == 2:
                self.spellcastingMod -= 60
            elif self.tipoFeitico.get() == 3:
                self.spellcastingMod -= 30
            elif self.tipoFeitico.get() == 4:
                self.spellcastingMod -= 25
            elif self.tipoFeitico.get() == 5:
                self.spellcastingMod -= 20
            elif self.tipoFeitico.get() == 6:
                self.spellcastingMod -= 15
            elif self.tipoFeitico.get() == 7:
                self.spellcastingMod -= 10
        
        elif self.clvltoSLvl.get() == -2: #Diferença do Caster Level para Spell Level -2
            if self.tipoFeitico.get() == 0:
                self.spellcastingMod -= 90
            elif self.tipoFeitico.get() == 1:
                self.spellcastingMod -= 85
            elif self.tipoFeitico.get() == 2:
                self.spellcastingMod -= 65
            elif self.tipoFeitico.get() == 3:
                self.spellcastingMod -= 35
            elif self.tipoFeitico.get() == 4:
                self.spellcastingMod -= 30
            elif self.tipoFeitico.get() == 5:
                self.spellcastingMod -= 25
            elif self.tipoFeitico.get() == 6:
                self.spellcastingMod -= 20
            elif self.tipoFeitico.get() == 7:
                self.spellcastingMod -= 15
        
        elif self.clvltoSLvl.get() == -3: #Diferença do Caster Level para Spell Level -3
            if self.tipoFeitico.get() == 0:
                self.spellcastingMod -= 40
            elif self.tipoFeitico.get() == 1:
                self.spellcastingMod -= 95
            elif self.tipoFeitico.get() == 2:
                self.spellcastingMod -= 70
            elif self.tipoFeitico.get() == 3:
                self.spellcastingMod -= 30
            elif self.tipoFeitico.get() == 4:
                self.spellcastingMod -= 35
            elif self.tipoFeitico.get() == 5:
                self.spellcastingMod -= 30
            elif self.tipoFeitico.get() == 6:
                self.spellcastingMod -= 25
            elif self.tipoFeitico.get() == 7:
                self.spellcastingMod -= 20
        
        elif self.clvltoSLvl.get() == -4: #Diferença do Caster Level para Spell Level -4
            if self.tipoFeitico.get() == 0:
                self.spellcastingMod -= 45
            elif self.tipoFeitico.get() == 1:
                self.spellcastingMod -= 100
            elif self.tipoFeitico.get() == 2:
                self.spellcastingMod -= 75
            elif self.tipoFeitico.get() == 3:
                self.spellcastingMod -= 45
            elif self.tipoFeitico.get() == 4:
                self.spellcastingMod -= 40
            elif self.tipoFeitico.get() == 5:
                self.spellcastingMod -= 35
            elif self.tipoFeitico.get() == 6:
                self.spellcastingMod -= 30
            elif self.tipoFeitico.get() == 7:
                self.spellcastingMod -= 25
        
        elif self.clvltoSLvl.get() == -5: #Diferença do Caster Level para Spell Level -5
            if self.tipoFeitico.get() == 0:
                self.spellcastingMod -= 30
            elif self.tipoFeitico.get() == 1:
                self.spellcastingMod -= 85
            elif self.tipoFeitico.get() == 2:
                self.spellcastingMod -= 60
            elif self.tipoFeitico.get() == 3:
                self.spellcastingMod -= 30
            elif self.tipoFeitico.get() == 4:
                self.spellcastingMod -= 25
            elif self.tipoFeitico.get() == 5:
                self.spellcastingMod -= 20
            elif self.tipoFeitico.get() == 6:
                self.spellcastingMod -= 15
            elif self.tipoFeitico.get() == 7:
                self.spellcastingMod -= 10
        
        elif self.clvltoSLvl.get() < -5 and self.clvltoSLvl.get() > -8: #Diferença do Caster Level para Spell Level -6 a -7
            if self.tipoFeitico.get() == 0:
                self.spellcastingMod -= 70
            elif self.tipoFeitico.get() == 1:
                self.spellcastingMod -= 125
            elif self.tipoFeitico.get() == 2:
                self.spellcastingMod -= 100
            elif self.tipoFeitico.get() == 3:
                self.spellcastingMod -= 70
            elif self.tipoFeitico.get() == 4:
                self.spellcastingMod -= 65
            elif self.tipoFeitico.get() == 5:
                self.spellcastingMod -= 60
            elif self.tipoFeitico.get() == 6:
                self.spellcastingMod -= 55
            elif self.tipoFeitico.get() == 7:
                self.spellcastingMod -= 50

        elif self.clvltoSLvl.get() < -7 and self.clvltoSLvl.get() > -11: #Diferença do Caster Level para Spell Level -8 a -10
            if self.tipoFeitico.get() == 0:
                self.spellcastingMod -= 95
            elif self.tipoFeitico.get() == 1:
                self.spellcastingMod -= 150
            elif self.tipoFeitico.get() == 2:
                self.spellcastingMod -= 125
            elif self.tipoFeitico.get() == 3:
                self.spellcastingMod -= 95
            elif self.tipoFeitico.get() == 4:
                self.spellcastingMod -= 90
            elif self.tipoFeitico.get() == 5:
                self.spellcastingMod -= 85
            elif self.tipoFeitico.get() == 6:
                self.spellcastingMod -= 80
            elif self.tipoFeitico.get() == 7:
                self.spellcastingMod -= 75
        
        elif self.clvltoSLvl.get() < -10 and self.clvltoSLvl.get() > -16: #Diferença do Caster Level para Spell Level -11 a -15
            if self.tipoFeitico.get() == 0:
                self.spellcastingMod -= 120
            elif self.tipoFeitico.get() == 1:
                self.spellcastingMod -= 175
            elif self.tipoFeitico.get() == 2:
                self.spellcastingMod -= 150
            elif self.tipoFeitico.get() == 3:
                self.spellcastingMod -= 120
            elif self.tipoFeitico.get() == 4:
                self.spellcastingMod -= 115
            elif self.tipoFeitico.get() == 5:
                self.spellcastingMod -= 110
            elif self.tipoFeitico.get() == 6:
                self.spellcastingMod -= 105
            elif self.tipoFeitico.get() == 7:
                self.spellcastingMod -= 100
        
        elif self.clvltoSLvl.get() < -15 and self.clvltoSLvl.get() > -21: #Diferença do Caster Level para Spell Level -16 a -20
            if self.tipoFeitico.get() == 0:
                self.spellcastingMod -= 170
            elif self.tipoFeitico.get() == 1:
                self.spellcastingMod -= 225
            elif self.tipoFeitico.get() == 2:
                self.spellcastingMod -= 200
            elif self.tipoFeitico.get() == 3:
                self.spellcastingMod -= 170
            elif self.tipoFeitico.get() == 4:
                self.spellcastingMod -= 165
            elif self.tipoFeitico.get() == 5:
                self.spellcastingMod -= 160
            elif self.tipoFeitico.get() == 6:
                self.spellcastingMod -= 155
            elif self.tipoFeitico.get() == 7:
                self.spellcastingMod -= 150
        
        print(self.spellcastingMod)
        
        #Non-instantaneous Spell Cast as a Snap Action
        if self.conjSnapA.get() == 1:
            self.spellcastingMod -= 20
        
        
        
        #Calculo de PP Usados
        self.calcPPUsado()


        
        #Tipo de Lista de Feitiços
        if self.tipoListaF.get() == 'Own Base, Own Realm':
            self.spellcastingMod += 10
        elif self.tipoListaF.get() == 'Open, Own Realm':
            self.spellcastingMod += 5
        elif self.tipoListaF.get() == 'Closed, Own Realm':
            self.spellcastingMod += 0
        elif self.tipoListaF.get() == 'Arcane Lists':
            self.spellcastingMod -= 5
        elif self.tipoListaF.get() == 'Other Base, Own Realm':
            self.spellcastingMod -= 10
        elif self.tipoListaF.get() == 'Open List, Other Realm':
            self.spellcastingMod -= 10
        elif self.tipoListaF.get() == 'Closed List, Other Realm':
            self.spellcastingMod -= 20
        elif self.tipoListaF.get() == 'Base List, Other Realm':
            self.spellcastingMod -= 30     
        
        
        
        #Modificador de mãos livres
        if self.maosLivres.get() == 'Nenhuma':      
            if self.reinoPoder.get() == 'Channeling':
                self.spellcastingMod -= 20
            elif self.reinoPoder.get() == 'Essence':
                self.spellcastingMod -= 30
            elif self.reinoPoder.get() =='Mentalism':
                self.spellcastingMod -= 0
        
        elif self.maosLivres.get() == 'Duas': 
            if self.reinoPoder.get() == 'Channeling':
                self.spellcastingMod += 5
            elif self.reinoPoder.get() == 'Essence':
                self.spellcastingMod += 10
            elif self.reinoPoder.get() =='Mentalism':
                self.spellcastingMod -= 0
        
        
        
        #Moficador do Uso da Voz
        if self.voz.get() == 'Sem Voz':
            if self.reinoPoder.get() == 'Channeling':
                self.spellcastingMod -= 10
            elif self.reinoPoder.get() == 'Essence':
                self.spellcastingMod -= 5
            elif self.reinoPoder.get() =='Mentalism':
                self.spellcastingMod -= 0
        
        elif self.voz.get() == 'Normal':
            if self.reinoPoder.get() == 'Channeling':
                self.spellcastingMod += 5
            elif self.reinoPoder.get() == 'Essence':
                self.spellcastingMod += 0
            elif self.reinoPoder.get() =='Mentalism':
                self.spellcastingMod -= 0
        
        elif self.voz.get() == 'Grito':
            if self.reinoPoder.get() == 'Channeling':
                self.spellcastingMod += 10
            elif self.reinoPoder.get() == 'Essence':
                self.spellcastingMod += 5
            elif self.reinoPoder.get() =='Mentalism':
                self.spellcastingMod -= 0
        


        #Modificadores do Elmo
        if self.elmo.get() == 'Couro':
            if self.reinoPoder.get() == 'Channeling':
                self.spellcastingMod += 0
            elif self.reinoPoder.get() == 'Essence':
                self.spellcastingMod -= 20
            elif self.reinoPoder.get() =='Mentalism':
                self.spellcastingMod -= 30
        
        elif self.elmo.get() == 'Couro e Metal':
            if self.reinoPoder.get() == 'Channeling':
                self.spellcastingMod -= 10
            elif self.reinoPoder.get() == 'Essence':
                self.spellcastingMod -= 30
            elif self.reinoPoder.get() =='Mentalism':
                self.spellcastingMod -= 40
        
        elif self.elmo.get() == 'Metal':
            if self.reinoPoder.get() == 'Channeling':
                self.spellcastingMod -= 20
            elif self.reinoPoder.get() == 'Essence':
                self.spellcastingMod -= 40
            elif self.reinoPoder.get() =='Mentalism':
                self.spellcastingMod -= 60
        



        #Modificadores vindo da Materia Carregada
        self.calcMateriaCarregada()



        #Modificadores do Tipo da Armadura
        if self.tipoArm.get() == 'ATs 5, 6':
            if self.reinoPoder.get() == 'Essence':
                self.spellcastingMod -= 10
     
        elif self.tipoArm.get() == 'ATs 7, 8':
            if self.reinoPoder.get() == 'Essence':
                self.spellcastingMod -= 20

        elif self.tipoArm.get() == 'ATs 9, 10':
           if self.reinoPoder.get() == 'Essence':
                self.spellcastingMod -= 25

        elif self.tipoArm.get() == 'AT 11':
            if self.reinoPoder.get() == 'Essence':
                self.spellcastingMod -= 40

        elif self.tipoArm.get() == 'AT 12':
            if self.reinoPoder.get() == 'Essence':
                self.spellcastingMod -= 50

        elif self.tipoArm.get() == 'ATs 13, 14':
            if self.reinoPoder.get() == 'Essence':
                self.spellcastingMod -= 40
            elif self.reinoPoder.get() == 'Essence':
                self.spellcastingMod -= 30

        elif self.tipoArm.get() == 'ATs 15, 16':
            if self.reinoPoder.get() == 'Essence':
                self.spellcastingMod -= 70
            elif self.reinoPoder.get() == 'Essence':
                self.spellcastingMod -= 60
        
        elif self.tipoArm.get() == 'ATs 17, 18':
            if self.reinoPoder.get() == 'Essence':
                self.spellcastingMod -= 35
            elif self.reinoPoder.get() == 'Essence':
                self.spellcastingMod -= 45
        elif self.tipoArm.get() == 'AT 19':
            if self.reinoPoder.get() == 'Essence':
                self.spellcastingMod -= 60
            elif self.reinoPoder.get() == 'Essence':
                self.spellcastingMod -= 75
        elif self.tipoArm.get() == 'AT 20':
            if self.reinoPoder.get() == 'Essence':
                self.spellcastingMod -= 75
            elif self.reinoPoder.get() == 'Essence':
                self.spellcastingMod -= 90
        


        #Bônus de Lista de Feitiços
        self.spellcastingMod += self.spellListBonus.get() 


    def calcMateriaCarregada(self):
        if self.reinoPoder.get() == 'Channeling':
            if self.mI.get() > 10:
                self.spellcastingMod -= (1 * (self.mI - 10) // 1)
        
        elif self.reinoPoder.get() == 'Essence':
            if self.mOV.get() > 50:
                self.spellcastingMod -= (1 * (self.mI - 50) // 5)
            elif self.mONV.get() > 10:
                self.spellcastingMod -= (1 * (self.mI - 10) // 1)
            if self.mI.get() > 10:
                self.spellcastingMod -= (2 * (self.mI - 10) // 1)
  

    def calcPPUsado(self):
        soma = self.pPCorrente.get() - self.pPTotais.get()
        
        if soma > self.pPTotais.get() / 4 and soma <= self.pPTotais.get() / 2:
            self.spellcastingMod -= 10
        elif soma > self.pPTotais.get() / 2 and soma <= self.pPTotais.get() / 1.33:
           self.spellcastingMod -= 20
        elif soma > self.pPTotais.get() / 1.33:
            self.spellcastingMod -= 30

    
    def resultadoSCM(self):
        if self.valorSoma < -75:
            self.resultadoFinal = '''
~~~~~~~~~ Falha Espetacular ~~~~~~~~
Seu feitiço falha. Role na tabela de falhas
de feitiços e subitraia o triplo do total
dos modificadores aplicáveis.'''
        elif (self.valorSoma > -75 and self.valorSoma < 2):
            self.resultadoFinal = '''
~~~~~~~~~~ Falha Absoluta ~~~~~~~~~~
Seu feitiço falha. Role na tabela de falhas
de feitiços e subitraia o dobro do total
dos modificadores aplicáveis.'''
        elif (self.valorSoma > 1 and self.valorSoma < 25):
            self.resultadoFinal = '''
~~~~~~~~~~ Falha Absoluta ~~~~~~~~~~
Seu feitiço falha. Role na tabela de falhas
de feitiços e subitraia 
os modificadores aplicáveis. ''' 
        elif (self.valorSoma == 66):
            self.resultadoFinal = '''
~~~~~~~~~~ EVENTO INCOMUM ~~~~~~~~~~
Você fica confuso e de alguma forma conjura
o feitiço errado. O Mestre escolhe randômicamente
um de seus feitiços e o conjura em um alvo e 
alcance decidido por ele. '''
        elif (self.valorSoma > 25 and self.valorSoma < 41):
            self.resultadoFinal = '''
~~~~~~~~~~~~ Sucesso Parcial ~~~~~~~~~
Você completa parte da conjuração do
seu feitiço. Você pode conjurá-lo no turno
seguinte como 50% da atividade de ação.
Uma manobra estática não será requerida'''
        elif (self.valorSoma > 40 and self.valorSoma < 61):
            self.resultadoFinal = '''
~~~~~~~~~~~~ Quase Sucesso ~~~~~~~~~
Você conjura seu feitiço normalmente
no final da fase deliberada 
do turno corrente.'''
        elif (self.valorSoma == 100):
            self.resultadoFinal = '''
~~~~~~~~~~ Sucesso Incomum ~~~~~~~~~
Seu feitiço é conjurado 
e você ganha +30 de bônus na
sua próxima conjuração que
requeira uma manobra estática nos
próximos 10 minutos'''
        elif (self.valorSoma > 60 and self.valorSoma < 126):
            self.resultadoFinal = '''
~~~~~~~~~~~~~~ Sucesso ~~~~~~~~~~~~~
Seu feitiço é conjurado normalmente.'''
        elif (self.valorSoma > 125):
            self.resultadoFinal = '''
~~~~~~~~~ Sucesso Absoluto ~~~~~~~~~
eu feitiço é conjurado 
e você ganha +10 de bônus na
sua próxima conjuração que
requeira uma manobra estática nos
próximos 10 minutos'''

        lRolagem.config(text=obj.valorSoma)      
        lResultadoFinal.config(text=obj.resultadoFinal)


    def resultado(self):
        if self.tipoDeSpell.get() == 'Feitiço Automático':
            lResultadoSoma.configure(text='')
            lRolagem.config(text='')      
            lResultadoFinal.config(text='')
            self.dadoFechado()
        else:
            ldado.configure(text='')
            self.dadoAberto()
            self.modificadores()

            self.valorSoma = self.spellcastingMod + self.valorDado
            lResultadoSoma.config(text='O valor total foi: ' +str(self.valorSoma))
            self.resultadoSCM()





obj = SpellLaw('obj')


janela = tk.Tk()
janela.title("Rolemaster")
janela.geometry("652x930")
janela.resizable(False, False)
janela.grid_rowconfigure(6, weight=1)

style = ttk.Style()
style.theme_use('vista')

style.configure("Pink.TLabel", foreground="pink", font=('Arial Bold', 10))



#Botão Conjurar
botaoRolar = ttk.Button(janela, text="Conjurar", command=obj.resultado)
botaoRolar.grid(column=0, row=4, columnspan=2, padx=10)



#logo
logo = tk.PhotoImage(file='logoSpell.png')
lLogo = ttk.Label(janela, image=logo)
lLogo.grid(column=0, row=0, columnspan=2, sticky='')



#Resultado
LFResultado = ttk.LabelFrame(janela, text="Resultados", padding=10)
LFResultado.grid(row=5, column=0, rowspan=6, columnspan=2, sticky='nsew', padx=10, pady=10)

lResultadoFinal = ttk.Label(LFResultado, text='', font=('Arial Bold', 10), anchor='center', justify='center')
lResultadoFinal.grid(column=0, row=2, sticky='nsew')

lResultadoSoma = ttk.Label(LFResultado, text='', font=('Arial Bold', 10), anchor='center', justify='center')
lResultadoSoma.grid(column=0, row=1, sticky='nsew')

lRolagem = ttk.Label(LFResultado, text='', font=('Arial Bold', 15), anchor='center', justify='center')
lRolagem.grid(column=0, row=0, sticky='nsew')

LFResultado.columnconfigure(0, weight=1)
LFResultado.rowconfigure(0, weight=1)
LFResultado.rowconfigure(1, weight=1)
LFResultado.rowconfigure(2, weight=1)



#Label Dado
ldado = tk.Label(LFResultado, text='')
ldado.grid(column=0, row=0)



### Labels ###

#Labels de Entrada
#LabelFrame (Modificadores)
lFModificadores = ttk.LabelFrame(janela, text='Modificadores', padding=10)
lFModificadores.grid(column=0, row=1, padx=10)

#Spell List
lSpellList = ttk.Label(lFModificadores, text='Bônus da Lista de Feitiços', font=('Arial Bold', 10))
lSpellList.grid(column=0, row=0)

obj.spellListBonus = tk.IntVar()
eSpellListBonus = ttk.Entry(lFModificadores, textvariable=obj.spellListBonus, width=5)
eSpellListBonus.grid(column=1, row=0, padx=10)


#Diferença do Caster pra Spell
lClvltoSLvl = ttk.Label(lFModificadores, text="Nvl de Conjurador - Nvl de Feitiço", font=('Arial Bold', 10))
lClvltoSLvl.grid(column=0, row=1)

obj.clvltoSLvl = tk.IntVar()
eClvltoSLvl = ttk.Entry(lFModificadores, textvariable=obj.clvltoSLvl, width=5)
eClvltoSLvl.grid(column=1, row=1, padx=10)


#Pontos de Poder
lPPTotais = ttk.Label(lFModificadores, text="PP Totais", style="Pink.TLabel")
lPPTotais.grid(column=0, row=3)

obj.pPTotais = tk.IntVar()
ePPTotais = ttk.Entry(lFModificadores, textvariable=obj.pPTotais, width=5)
ePPTotais.grid(column=1, row=3, padx=10)

lPPCorrente = ttk.Label(lFModificadores, text="PP Corrente", style="Pink.TLabel")
lPPCorrente.grid(column=0, row=4)

obj.pPCorrente = tk.IntVar()
ePPCorrente = ttk.Entry(lFModificadores, textvariable=obj.pPCorrente, width=5)
ePPCorrente.grid(column=1, row=4, padx=10)


### Condições ###

lFCondicoes = ttk.LabelFrame(janela, text='Condições', padding=10)
lFCondicoes.grid(column=0, row=2, padx=10)

#Metodos de Conjuração
lTipoConjuramento = ttk.Label(lFCondicoes, text='Metodo de Conjuração', font=('Arial Bold', 10))
lTipoConjuramento.grid(column=0, row=0)

obj.tipoDeSpell = ttk.Combobox(lFCondicoes)
obj.tipoDeSpell['values']= ('Feitiço Automático', 'Manobra de Conjuramento')
obj.tipoDeSpell.grid(column=1, row=0, padx=10)
obj.tipoDeSpell.current(0)

#Reino de Poder
lReinoPoder = ttk.Label(lFCondicoes, text='Reino de Poder', font=('Arial Bold', 10))
lReinoPoder.grid(column=0, row=1)

obj.reinoPoder = ttk.Combobox(lFCondicoes)
obj.reinoPoder['values']= ('Channeling', 'Essence', 'Mentalism')
obj.reinoPoder.grid(column=1, row=1, padx=10)
obj.reinoPoder.current(1)

#Tipo de Lista de Feitiços
lTipoListaF = ttk.Label(lFCondicoes, text='Tipo de Lista de Feitiços', font=('Arial Bold', 10))
lTipoListaF.grid(column=0, row=2)

obj.tipoListaF = ttk.Combobox(lFCondicoes)
obj.tipoListaF['values']= ('Own Base, Own Realm', 'Open, Own Realm', 'Closed, Own Realm', 'Arcane Lists',
    'Other Base, Own Realm', 'Open List, Other Realm', 'Closed List, Other Realm', 'Base List, Other Realm')
obj.tipoListaF.grid(column=1, row=2, padx=10)
obj.tipoListaF.current(0)


#Mãos Livres
lMaosLivres = ttk.Label(lFCondicoes, text='Mãos Livres', font=('Arial Bold', 10))
lMaosLivres.grid(column=0, row=3)

obj.maosLivres = ttk.Combobox(lFCondicoes)
obj.maosLivres['values']= ('Duas', 'Uma', 'Nenhuma')
obj.maosLivres.grid(column=1, row=3, padx=10)
obj.maosLivres.current(0)

#Uso da Voz
lVoz = ttk.Label(lFCondicoes, text='Uso da Voz', font=('Arial Bold', 10))
lVoz.grid(column=0, row=4)

obj.voz = ttk.Combobox(lFCondicoes)
obj.voz['values']= ('Sem Voz', 'Sussuro', 'Normal', 'Grito')
obj.voz.grid(column=1, row=4, padx=10)
obj.voz.current(2)

#Elmo
lElmo = ttk.Label(lFCondicoes, text='Elmo', font=('Arial Bold', 10))
lElmo.grid(column=0, row=5)

obj.elmo = ttk.Combobox(lFCondicoes)
obj.elmo['values']= ('Nenhum', 'Couro', 'Couro e Metal', 'Metal')
obj.elmo.grid(column=1, row=5, padx=10)
obj.elmo.current(0)



### Equipamento ###

lFEquipamento = ttk.LabelFrame(janela, text='Equipamento', padding=10)
lFEquipamento.grid(column=0, row=3, columnspan=2, sticky='', padx=10, pady=10)

#Material Orgânico, vivo
lMOV = ttk.Label(lFEquipamento, text="Peso do Material Orgânico, vivo", font=('Arial Bold', 10))
lMOV.grid(column=0, row=0)

obj.mOV = tk.IntVar()
eMOV = ttk.Entry(lFEquipamento, textvariable=obj.mOV, width=5)
eMOV.grid(column=1, row=0, padx=10)

#Material Orgânico, não-vivo
lMONV = ttk.Label(lFEquipamento, text="Peso do Material Orgânico, não-vivo", font=('Arial Bold', 10))
lMONV.grid(column=0, row=1)

obj.mONV = tk.IntVar()
eMONV = ttk.Entry(lFEquipamento, textvariable=obj.mONV, width=5)
eMONV.grid(column=1, row=1, padx=10)

#Material Inorgânico
lMONV = ttk.Label(lFEquipamento, text="Peso do Material Inorgânico", font=('Arial Bold', 10))
lMONV.grid(column=0, row=2)

obj.mI = tk.IntVar()
eMI = ttk.Entry(lFEquipamento, textvariable=obj.mI, width=5)
eMI.grid(column=1, row=2, padx=10)

#Tipo de Armadura
lTipoArm = ttk.Label(lFEquipamento, text='Tipo de Armadura', font=('Arial Bold', 10))
lTipoArm.grid(column=0, row=3)

obj.tipoArm = ttk.Combobox(lFEquipamento, width=10)
obj.tipoArm['values']= ('ATs 1, 2, 3, 4', 'ATs 5, 6', 'ATs 7, 8', 'ATs 9, 10', 'AT 11', 'AT 12', 'ATs 13, 14',
    'ATs 15, 16', 'ATs 17, 18', 'AT 19', 'AT 20')
obj.tipoArm.grid(column=1, row=3, padx=10)
obj.tipoArm.current(0)


### Tipo do Feitiço ###

lFTipoFeitico = ttk.LabelFrame(janela, text='Preparação do Feitiço', padding=10)
lFTipoFeitico.grid(column=1, row=1, rowspan=2, pady=10, padx=10)

obj.tipoFeitico = tk.IntVar()
rInstantaneo = ttk.Radiobutton(lFTipoFeitico, text='Instantâneo', var=obj.tipoFeitico, value=0)
rInstantaneo.grid(column=0, row=0)

rZeroTurnos = ttk.Radiobutton(lFTipoFeitico, text='Menos de 1 Turno', var=obj.tipoFeitico, value=1)
rZeroTurnos.grid(column=0, row=1)

rUmTurno = ttk.Radiobutton(lFTipoFeitico, text='1 Turno', var=obj.tipoFeitico, value=2)
rUmTurno.grid(column=0, row=2)

rDoisTurnos = ttk.Radiobutton(lFTipoFeitico, text='2 Turnos', var=obj.tipoFeitico, value=3)
rDoisTurnos.grid(column=0, row=3)

rTresAQuatroTurnos = ttk.Radiobutton(lFTipoFeitico, text='3-4 Turnos', var=obj.tipoFeitico, value=4)
rTresAQuatroTurnos.grid(column=0, row=4)

rCincoASeisTurnos = ttk.Radiobutton(lFTipoFeitico, text='5-6 Turnos', var=obj.tipoFeitico, value=5)
rCincoASeisTurnos.grid(column=0, row=5)

rSeteAOito = ttk.Radiobutton(lFTipoFeitico, text='7-8 Turnos', var=obj.tipoFeitico, value=6)
rSeteAOito.grid(column=0, row=6)

rNoveAMaisTurnos = ttk.Radiobutton(lFTipoFeitico, text='9+ Turnos', var=obj.tipoFeitico, value=7)
rNoveAMaisTurnos.grid(column=0, row=7)

lFConjSnapA = ttk.LabelFrame(lFTipoFeitico, text='Conjurar na Snap Action', padding=10)
lFConjSnapA.grid(column=0, row=8)

obj.conjSnapA = tk.IntVar()
cConjSnapA = ttk.Checkbutton(lFConjSnapA, text='Conjur. Snap Action', var=obj.conjSnapA, onvalue=1)
cConjSnapA.grid(column=0, row=0)

janela.mainloop()