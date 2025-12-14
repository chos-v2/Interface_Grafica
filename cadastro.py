from PySimpleGUI import PySimpleGUI as sg

sg.theme('Reddit')
layout = [
    [sg.Text("Usuário"), sg.Input(key="usuario")],
    [sg.Text("Senha"), sg.Input(key="senha", password_char='*')],
    [sg.Checkbox("Salvar o login?")],
    [sg.Button("ENTRAR")]
]
janela_login = sg.Window("tela de login", layout)
login_sucesso = False

while True:
    eventos, valores = janela_login.read()
    if eventos == sg.WIN_CLOSED:
        break
    if eventos == "ENTRAR":
        if valores['usuario'] == 'Charles' and valores['senha'] == '123456':
            print("Bem vindo")
            janela_login.close()
            login_sucesso = True
        else:
            sg.popup_error('LOGIN OU SENHA INCORRETOS')
            janela_login['senha'].update(value='')

if login_sucesso:
    menu_layout = [
        [sg.Text("BEM VINDO")],
        [sg.Button("cadastrar cliente")],
        [sg.Button("sair")]
    ]
    menu_janela = sg.Window('Menu principal', menu_layout)

    while True:
        eventos_menu, valores_menu = menu_janela.read()
        if eventos_menu == sg.WIN_CLOSED or eventos_menu == 'sair':
            break
    menu_janela.close()
