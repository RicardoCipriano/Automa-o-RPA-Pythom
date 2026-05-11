# 🤖 RPA Híbrido: Web Scraping para Input em Sistema Desktop

Este projeto consiste em um robô desenvolvido para automatizar o fluxo de processamento de dados entre uma fonte de dados (Planilha Excel/Web) e um sistema legado (Aplicação Desktop .exe). É um exemplo real de como a automação pode eliminar tarefas de digitação repetitivas e reduzir o erro humano.

## 📝 O Problema (Cenário Real)
O processo manual exigia que um colaborador abrisse uma planilha, extraísse dados de um local específico (mapeamento de coordenadas) e realizasse o input manual desses dados em um sistema desktop de gestão que não possui API. Esse processo levava horas e era passível de erros de digitação.

## 🛠️ A Solução (O que o Robô faz)
1. **Leitura e Extração:** O robô acessa o local especificado e realiza o mapeamento dos dados em uma planilha Excel ou interface web.
2. **Processamento:** Os dados são estruturados e validados via Python.
3. **Integração Desktop:** O robô inicia a aplicação `.exe`, navega pelos menus e realiza o preenchimento automático (input) de cada campo utilizando técnicas de RPA Desktop.
4. **Finalização:** Gera um log da execução confirmando quais registros foram processados com sucesso.

## 🚀 Stack Tecnológica
- **Linguagem:** Python 3.x
- **RPA Desktop:** PyAutoGUI / Mouse (para interação com .exe)
- **Manipulação de Dados:** Pandas / Openpyxl (para leitura de Excel)
- **Interface Web (se aplicável):** Selenium / Playwright
- **Controle de Sistema:** OS / Subprocess (para manipulação do executável)

## 📋 Como funciona o Fluxo (Arquitetura)
▪ Ler o caminho para a leiutra dos dados da planilha
▪ Abrir a aplicação desktop
▪ Mapeamento dos elementos da interface grafica

▪ Dar entrada de dados no app desktop

‣ Action list

‣ If Condition

‣ Click in botaoDebito element

‣ Click in botaoCredito element
‣ Type Into campoDescricao field
‣ Type Into campoValor field
‣ Type Into campoData field
‣ Click in botaoConfirmar element
▪ Fechar aplicação após o termino dos input dos dados no sistema


---
## 🎥 Demonstração
*(Dica: Adicionado  aqui um video demonostração.mp4 do robô abrindo o .exe e preenchendo os campos sozinho!.)*

---
