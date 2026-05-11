from botcity.core import *
from datetime import datetime
from botcity.plugins.excel import *

class Bot:
    def bot(self):
        # Read Excel Activity
        # Displayname: Ler o caminho para a leiutra dos dados da planilha
        excelBot = BotExcelPlugin()
        file_or_path = "C:\\RPA-Projetos\\BankSystem_desafioP1\\extract.xlsx"

        listaExtrato = excelBot.read(file_or_path=file_or_path).as_list(sheet="extrato")[1:]
        # Open Application Activity
        # Displayname: Abrir a aplicação desktop
        pid = "BankSystem"
        title = "BankSystem - Jornada RPA"
        executablePath = "C:\\RPA-Projetos\\BankSystem_desafioP1\\BankSystem.exe"
        deskBot = DesktopBot()
        deskBot.execute(executablePath)
        deskBot.connect_to_app(backend=Backend.UIA, timeout=60000, pid=pid, title=title, path=executablePath)
        popup_Window = deskBot.find_app_window(waiting_time=10000, title=title)

        # DisplayName: Mapeamento dos elementos da interface grafica

        # Sequence: Body

        # Find App Element Activity
        # Displayname: Find_App_Element
        botaoDebito = deskBot.find_app_element(from_parent_window=popup_Window, waiting_time=10000, auto_id="rbDebito",)

        # Find App Element Activity
        # Displayname: Find_App_Element
        botaoCredito = deskBot.find_app_element(from_parent_window=popup_Window, waiting_time=10000, auto_id="rbCredito",)

        # Find App Element Activity
        # Displayname: Find_App_Element
        campoDescricao = deskBot.find_app_element(from_parent_window=popup_Window, waiting_time=10000, auto_id="txtDescricao",)

        # Find App Element Activity
        # Displayname: Find_App_Element
        campoValor = deskBot.find_app_element(from_parent_window=popup_Window, waiting_time=10000, auto_id="txtValor",)

        # Find App Element Activity
        # Displayname: Find_App_Element
        campoData = deskBot.find_app_element(from_parent_window=popup_Window, waiting_time=10000, auto_id="PART_TextBox",)

        # Find App Element Activity
        # Displayname: Find_App_Element
        botaoConfirmar = deskBot.find_app_element(from_parent_window=popup_Window, waiting_time=10000, auto_id="btnConfirmar",)

        # ForEach Activity
        # Displayname: Dar entrada de dados no app desktop
        for linha in listaExtrato:
            # Sequence: Body

            # DisplayName: Form_Element_Action_Desk

            # Sequence: Action list

            # Sequence: Conditional Structure

            # If Activity
            # Displayname: If Condition
            if linha[0]=="Débito":
                # Sequence: Body

                # Click Activity
                # Displayname: Click in botaoDebito element
                botaoDebito.click()

            # Else Activity
            # Displayname: Else
            else:
                # Sequence: Body

                # Click Activity
                # Displayname: Click in botaoCredito element
                botaoCredito.click()

            # Type Into Activity
            # Displayname: Type Into campoDescricao field
            campoDescricao.type_keys(keys=linha[1], with_spaces=True)

            # Type Into Activity
            # Displayname: Type Into campoValor field
            campoValor.type_keys(keys=linha[2], with_spaces=True)

            # Type Into Activity
            # Displayname: Type Into campoData field
            campoData.type_keys(keys=linha[3], with_spaces=True)

            # Click Activity
            # Displayname: Click in botaoConfirmar element
            botaoConfirmar.click()

        # Send Hotkey Activity
        # Displayname: Fechar aplicação após o termino dos input dos dados no sistema
        deskBot.alt_f4(wait=0)

        return
if __name__ == '__main__':
    bot = Bot()
    bot.bot()