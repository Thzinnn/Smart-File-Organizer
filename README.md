# Smart File Organizer

Organizador automático de arquivos para Windows, desenvolvido em Python. O programa separa arquivos por tipo em subpastas e registra cada movimentação em um arquivo de relatório.

## Recursos

- Seleção da pasta por uma janela gráfica no modo manual.
- Organização de arquivos e pastas sem precisar informar caminhos no modo manual.
- Execução automática todos os dias em um horário configurável no código.
- Criação automática das pastas de destino.
- Registro das movimentações em `relatório_limpeza.txt`.
- Tratamento de arquivos em uso ou que não puderem ser movidos.

## Categorias

| Tipo | Extensões |
| --- | --- |
| Documentos | `pdf`, `docx`, `odt`, `txt`, `doc`, `rtf` |
| Imagens | `png`, `jpg`, `jfif`, `jpeg`, `gif`, `svg`, `webp` |
| Planilhas | `csv`, `xlsx`, `ods` |
| Compactados | `zip`, `rar`, `7z`, `7zip` |
| Áudios | `mp3`, `wav`, `ogg` |
| Vídeos | `mp4`, `mkv`, `avi`, `mov` |
| Apresentações | `pptx` |
| Executáveis | `exe`, `msi`, `apk` |
| Outros | Extensões não listadas |
| Pastas | Diretórios encontrados na pasta selecionada |

As pastas criadas pelo programa e o arquivo `relatório_limpeza.txt` são preservados nas execuções seguintes.

## Requisitos

- Windows 10 ou superior.
- Python 3.8 ou superior instalado e disponível no PATH.
- `tkinter`, normalmente incluído na instalação padrão do Python para Windows.
- Biblioteca `schedule`, necessária apenas para o modo agendado.

## Instalação

1. Baixe o projeto pelo botão **Code > Download ZIP** no GitHub ou clone o repositório:

	```bash
	git clone https://github.com/Thzinnn/Smart-File-Organizer.git
	cd Smart-File-Organizer
	```

2. Confira se o Python está instalado:

	```bash
	python --version
	```

3. Para habilitar o modo agendado, instale a dependência:

	```bash
	python -m pip install schedule
	```

## Como usar

### Modo manual

Execute `Smart-File-Organizer.bat` com duplo clique. Uma janela será aberta para você selecionar a pasta que deseja organizar. O programa moverá os itens diretamente para subpastas dentro dela.

Também é possível executar pelo terminal:

```bash
python automacao_arquivos.py
```

Feche a janela do terminal depois que a organização terminar.

### Modo agendado

Antes da primeira execução, abra `automacao_arquivos_agendada.py` e altere estas duas configurações:

```python
pasta_origem = r"C:\Users\SeuUsuario\Downloads"
schedule.every().day.at("16:14").do(arrumar_arquivos, pasta_origem)
```

Use o caminho real da pasta entre aspas e informe o horário no formato `HH:MM`, usando a hora local do computador. Depois, execute `Smart-File-Organizer-Agendado.bat`.

O processo precisa permanecer aberto para verificar o horário e executar a organização. O script verifica tarefas pendentes a cada 60 segundos. Para interrompê-lo, pressione `Ctrl+C` no terminal.

Também é possível iniciar pelo terminal:

```bash
python automacao_arquivos_agendada.py
```

## Relatório

Após mover um arquivo, o programa cria ou atualiza `relatório_limpeza.txt` na pasta organizada. Cada linha informa a data, a hora, o nome do arquivo e a categoria de destino.

Arquivos abertos por outro programa são ignorados e exibidos como `Em uso`. Nomes repetidos ou outros erros de movimentação também são informados no terminal.

## Cuidados

- Faça um backup antes de organizar pastas importantes.
- O programa move os arquivos; ele não cria cópias e não possui desfazer automático.
- Teste primeiro em uma pasta com arquivos de exemplo.
- O modo agendado deve ser encerrado manualmente quando não for mais necessário.
- Arquivos sem extensão ou com extensões não cadastradas vão para `Outros`.

## Estrutura do projeto

```text
Smart-File-Organizer/
├── automacao_arquivos.py                  # Organização manual com janela de seleção
├── automacao_arquivos_agendada.py         # Organização diária em horário definido
├── Smart-File-Organizer.bat               # Atalho para o modo manual
├── Smart-File-Organizer-Agendado.bat      # Atalho para o modo agendado
└── README.md
```

## Licença

Este projeto ainda não possui uma licença definida. Consulte o autor antes de reutilizar ou distribuir o código em outro projeto.