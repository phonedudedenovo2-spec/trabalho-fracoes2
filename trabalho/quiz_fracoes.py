import tkinter as tk
from tkinter import messagebox
import random
from fractions import Fraction

# =============================
# Funções do Quiz
# =============================

def gerar_fracao(min_num=1, max_num=10):
    numerador = random.randint(min_num, max_num)
    denominador = random.randint(min_num, max_num)
    return Fraction(numerador, denominador)

def gerar_pergunta():
    f1 = gerar_fracao()
    f2 = gerar_fracao()
    tipo = random.choice(["somar", "subtrair", "comparar", "simplificar"])

    if tipo == "somar":
        resposta_certa = f1 + f2
        pergunta = f"Quanto é {f1} + {f2}?"
        opcoes = gerar_opcoes(resposta_certa)
    elif tipo == "subtrair":
        resposta_certa = f1 - f2
        pergunta = f"Quanto é {f1} - {f2}?"
        opcoes = gerar_opcoes(resposta_certa)
    elif tipo == "comparar":
        maior = f1 if f1 > f2 else f2
        resposta_certa = maior
        pergunta = f"Qual é maior: {f1} ou {f2}?"
        opcoes = [str(f1), str(f2)]
        random.shuffle(opcoes)
    else:  # simplificar
        f3 = gerar_fracao()
        resposta_certa = f3
        pergunta = f"Simplifique a fração {f3.numerator}/{f3.denominator}"
        opcoes = gerar_opcoes(resposta_certa)

    return pergunta, str(resposta_certa), opcoes

def gerar_opcoes(resposta_certa):
    """Gera múltiplas opções, incluindo a correta"""
    opcoes = {str(resposta_certa)}
    while len(opcoes) < 4:
        frac = gerar_fracao()
        opcoes.add(str(frac))
    return list(opcoes)

# =============================
# Interface Tkinter
# =============================

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quiz de Frações")
        self.pontos = 0
        self.pergunta_atual = 0
        self.total_perguntas = 5

        self.tela_titulo()

    def tela_titulo(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        titulo = tk.Label(self.root, text="🎮 Quiz de Frações 🎮", font=("Arial", 24, "bold"))
        titulo.pack(pady=40)

        start_btn = tk.Button(self.root, text="Iniciar Quiz", font=("Arial", 16), command=self.iniciar_quiz)
        start_btn.pack(pady=20)

    def iniciar_quiz(self):
        self.pontos = 0
        self.pergunta_atual = 0
        self.mostrar_pergunta()

    def mostrar_pergunta(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        if self.pergunta_atual >= self.total_perguntas:
            self.tela_final()
            return

        self.pergunta_atual += 1
        pergunta, self.resposta_certa, opcoes = gerar_pergunta()

        label = tk.Label(self.root, text=f"Pergunta {self.pergunta_atual}/{self.total_perguntas}", font=("Arial", 14))
        label.pack(pady=10)

        pergunta_label = tk.Label(self.root, text=pergunta, font=("Arial", 18))
        pergunta_label.pack(pady=20)

        for opcao in opcoes:
            btn = tk.Button(self.root, text=opcao, font=("Arial", 14),
                            command=lambda escolha=opcao: self.verificar_resposta(escolha))
            btn.pack(pady=5)

        placar = tk.Label(self.root, text=f"Placar: {self.pontos}", font=("Arial", 12))
        placar.pack(side="bottom", pady=10)

    def verificar_resposta(self, escolha):
        if escolha == self.resposta_certa:
            self.pontos += 1
            messagebox.showinfo("Resultado", "✅ Correto!")
        else:
            messagebox.showerror("Resultado", f"❌ Errado! Resposta certa: {self.resposta_certa}")

        self.mostrar_pergunta()

    def tela_final(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        fim = tk.Label(self.root, text="🎯 Fim do Quiz!", font=("Arial", 24, "bold"))
        fim.pack(pady=40)

        resultado = tk.Label(self.root, text=f"Você fez {self.pontos} ponto(s) de {self.total_perguntas}.",
                             font=("Arial", 16))
        resultado.pack(pady=20)

        restart_btn = tk.Button(self.root, text="Jogar Novamente", font=("Arial", 14), command=self.iniciar_quiz)
        restart_btn.pack(pady=10)

        sair_btn = tk.Button(self.root, text="Sair", font=("Arial", 14), command=self.root.quit)
        sair_btn.pack(pady=10)

# =============================
# Iniciar o app
# =============================

if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("500x500")
    app = QuizApp(root)
    root.mainloop()
