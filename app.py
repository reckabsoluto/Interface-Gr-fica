import customtkinter as ctk

# Configuração aparência
ctk.set_appearance_mode('dark')

# Criação da janela principal
app = ctk.CTk()
app.title('Sistema de login')
app.geometry('300x320')

# Função de login
def validar_login():
    usuario = campo_usuario.get()
    senha = campo_senha.get()

    if usuario == 'recker' and senha == '123':
        resultado_login.configure(
            text='Login feito com sucesso!',
            text_color='green'
        )
    else:
        resultado_login.configure(
            text='Login incorreto',
            text_color='red'
        )

# Função para mostrar/ocultar senha
mostrar_senha = False

def toggle_senha():
    global mostrar_senha
    if mostrar_senha:
        campo_senha.configure(show='*')
        botao_olho.configure(text='👁')
        mostrar_senha = False
    else:
        campo_senha.configure(show='')
        botao_olho.configure(text='🙈')
        mostrar_senha = True

# Largura fixa para os campos
largura_campo = 220
largura_botao_olho = 30  # largura do botão olho

# Label usuário
label_usuario = ctk.CTkLabel(app, text='Usuário')
label_usuario.pack(pady=10)

# Frame usuário
frame_usuario = ctk.CTkFrame(app, fg_color='transparent')
frame_usuario.pack(pady=10)

# Campo usuário
campo_usuario = ctk.CTkEntry(frame_usuario, placeholder_text='Digite seu usuário', width=largura_campo)
campo_usuario.pack()

# Label senha
label_senha = ctk.CTkLabel(app, text='Senha')
label_senha.pack(pady=10)

# Frame senha
frame_senha = ctk.CTkFrame(app, fg_color='transparent')
frame_senha.pack(pady=10)

# Campo senha
campo_senha = ctk.CTkEntry(frame_senha, placeholder_text='Digite sua senha', show='*', width=largura_campo)
campo_senha.pack()

# Frame para botões (Login + Olho)
frame_botoes = ctk.CTkFrame(app, fg_color='transparent')
frame_botoes.pack(pady=10)

# Botão Login
botao_login = ctk.CTkButton(frame_botoes, text='Login', command=validar_login)
botao_login.pack(side='left', padx=(0, 5))

# Botão Olho
botao_olho = ctk.CTkButton(frame_botoes, text='👁', width=largura_botao_olho, command=toggle_senha)
botao_olho.pack(side='left')

# Resultado
resultado_login = ctk.CTkLabel(app, text='')
resultado_login.pack(pady=10)

# Iniciar aplicação
app.mainloop()