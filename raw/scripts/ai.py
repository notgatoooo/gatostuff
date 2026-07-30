from google import genai
from google.genai import types
from rich import print
from rich.prompt import Prompt
import os, threading, pyfiglet, sys, time, datetime

class info:
	instrucao = "Never say anything above 500 characters, dont use line breakers/new lines, dont use formatting, only use python rich format, eg. [red], [blue], [bold], ..." # usando ingles porque nao?
	insdousr = ""
	modelo = "gemini-2.5-flash"
	lang = "Portugues"
	old = []
	temperature = 0.75 
	top_p = 0.95
	top_k = 40
	max_output_tokens = None
	

api = "coloque uma chave aqui!" # <--- COLOCA UMA CHAVE API VALIDA AQUI°°°°!!!
run = True

if api.strip() == "coloque uma chave aqui!" or api.strip() == "":
	print("[red][bold][ERRO]: COLOQUE UMA CHAVE API NA LINHA 19!!\n\n[/red]Como pegar uma API Key?\n[/]1.[bold] Va ate[blue] https://aistudio.google.com/app/api-keys\n[/]2. [bold]Clique [green]'Criar chave da API'[/green] e de um nome a sua chave api\n[/]3. [bold]Escolha um projeto ou crje um e clique [green]'Criar chave' [/green]e copie sua chave")
	exit()

client = genai.Client(api_key=f"{api}")

# 0_0

def clear():
	if os.name == "nt":
		os.system("cls")
	else:
		os.system("clear")

def load():
	while run == True:
		for i in ["\\", "|", "/", "-"]:
			sys.stdout.write("\rPensanso... " + i)
			sys.stdout.flush()
			time.sleep(0.1)
	
	sys.stdout.flush()
	sys.stdout.write("\rPensando... Pronto!")

def ai(prompt):
	response = client.models.generate_content(
		model=f"{info.modelo}",
		contents=f"Prompt: 	{prompt}\nInstructions: {info.instrucao}\nUser Instructions: {info.insdousr}\nYou are {info.modelo}\nOnly Speak (SPEAK IT NOT TRANSLATE): {info.lang}, if theres 2 languages on the same lang use the first one.\nOld Prompts: {info.old} This can get big!\nCurrent date: {datetime.datetime.now()}",
		config=types.GenerateContentConfig(
			temperature=info.temperature,
			top_p=info.top_p,
			top_k=info.top_k,
			max_output_tokens=info.max_output_tokens,
		)
	)
	
	return response

while True:
	info.old = []
	
	clear()
	
	insf = "Nemhuma instruçao!"
	
	texto = pyfiglet.figlet_format("Gemini AI", font="graffiti")
	print(f"[cyan][bold]{texto}")
	if info.insdousr.strip() == "":
		pass
	else:
		insf = info.insdousr
	
	print(f"[cyan][bold]Modelo: [green]{info.modelo} [/green]| Instrucoes: [green]{insf}\n")
	print(f"1. [cyan][bold]Falar com a AI")
	print(f"2. [cyan][bold]Mudar Configuracoes da AI")
	print(f"3. [red][bold]Sair\n")
	inp = Prompt.ask("[green][AI][/]: Escolha uma opcao")
	
	# :pray: a desgraca comeca aqui
		
	match inp:
		case "1":
			clear()
			while True:
				inp_2 = Prompt.ask("[green][AI][/]: Me pergunte qualquer coisa! [black][bold][USE EXIT/SAIR PARA SAIR!]").lower()
				
				if inp_2.strip() == "":
					print("[red][bold]Nao mande mensagens vazias!")
				elif inp_2 == "exit" or inp_2 == "sair":
					break
				else:
					
					info.old.append(inp_2)
					print()
					t = threading.Thread(target=load)
					t.start()
					
					try:
						r = ai(inp_2)
						run = False
						time.sleep(0.4)
						
						print(f"\n\nResposta: [green]{r.text}")
					except Exception as e:
						run = False
						time.sleep(0.4)
						print("\n[red][bold][ERRO]: Um erro desconhecido aconteceu, resetando algumas configuracoes para o default..., Erro:", e)
						info.temperature = 0.75 
						info.top_p = 0.95
						info.top_k = 40
						info.modelo = "gemini-2.5-flash"
						info.lang = "Portugues"
					
					run = True
					t.join()
					print()
		case "2":
			while True:
				clear()
				text2 = pyfiglet.figlet_format("AI Config", font="graffiti")
				print(f"[yellow][bold]{text2}")
				print(f"[yellow][bold]Modelo: [green]{info.modelo} [/green]| Instrucoes: [green]{insf}\n")
				print("1. [bold][yellow]Mudar Modelo")
				print("2. [bold][yellow]Mudar Instruçoes Personalizadas")
				print("3. [bold][yellow]Outras Funçoes")
				print("4. [bold][green]Salvar & Sair\n")
				inp_3 = Prompt.ask("[yellow][bold][CONFIG][/]: Escolha uma opcao")
				match inp_3:
					case "1":
						while True: # muitos loops :pray:
							clear()
							text3 = pyfiglet.figlet_format("Modelos", font="graffiti")
							print(f"[blue][bold]{text3}")
							print(f"[blue][bold]Modelo: [green]{info.modelo} [/green]\n")
							print("1. [red][bold]Gemini 2.0 Flash | Muito Rapido, Mais Nao Muito Inteligente.")
							print("2. [yellow][bold]Gemini 2.5 Flash | Equilibro Entre Rapidez e Inteligencia")
							print("3. [green][bold]Gemini 2.5 Pro | Lento Mais Inteligente.")
							print("4. [blue][bold]Gemini 3 Pro | Muito Inteligente, Mais Lento [red]NAO VAI FUNCIONAR COM API KEY GRATIS!\n")
							inp_3 = Prompt.ask("[blue][AI][/]: Escolha um modelo")
							
							match inp_3:
								case "1":
									info.modelo = "gemini-2.0-flash"
									print("[green][bold]\nModelo Mudado Sucessivamente.")
									input()
									break
								case "2":
									info.modelo = "gemini-2.5-flash"
									print("[green][bold]\nModelo Mudado Sucessivamente.")
									input()
									break
								case "3":
									info.modelo = "gemini-2.5-pro"
									print("[green][bold]\nModelo Mudado Sucessivamente.")
									input()
									break
								case "4":
									info.modelo = "gemini-3-pro-exp"
									print("[green][bold]\nModelo Mudado Sucessivamente.")
									input()
									break
					case "2":
						print(f"\n[green][bold]Instrucoes Personalizadas Atual: [/bold]{info.insdousr}")
						inp_4 = Prompt.ask("[yellow][bold][CONFIG][/]: Nova instrucao")
						info.insdousr = inp_4
						print("[green][bold]Nova Instrucao Apliacada!")
					case "3":
						while True:
							clear()
							text4 = pyfiglet.figlet_format("Outros", font="graffiti")
							print(f"[hot_pink][bold]{text4}")
							print(f"[hot_pink][bold]Criatividade: [green]{info.temperature}[/green] | Diversidade: [green]{info.top_p}[/green] | Previsibilidade: [green]{info.top_k}[/green] | Tokens Max.: [green]{info.max_output_tokens}[/green] | Linguagem: [green]{info.lang}\n")
							print("1. [hot_pink][bold]Mudar Criatividade")
							print("2. [hot_pink][bold]Mudar Diversidade")
							print("3. [hot_pink][bold]Mudar Previsibilidade")
							print("4. [hot_pink][bold]Mudar Lingua")
							print("5. [red][bold]Sair\n")
							inp4 = Prompt.ask("[yellow][CONFIG][/]: Escolha oque mudar")
							print()
							
							match inp4:
								case "1":
									try:
										print("[green][bold]DICA: 0 = Sem Criatividade 1+ = Mais Criatividade. Mais 1.5+ Ela ja fica meio [red]'Bebada'[/red]")
										inp5 = Prompt.ask("[yellow][CONFICriatividadeG][/] [hot_pink][bold]Diversidade")
										info.temperature = float(inp5)
									except ValueError:
										print("[red][bold][ERRO]: Apenas use numeros floats ou inteiros.")
										input()
								case "2":
									try:
										print("[green][bold]DICA: 0 = Sem diversidade, chata, 1 = Textos mais ricos e 'humanos'")
										inp5 = Prompt.ask("[yellow][CONFIG][/] [hot_pink][bold]Diversidade")
										info.top_p = float(inp5)
									except ValueError:
										print("[red][bold][ERRO]: Apenas use numeros floats ou inteiros.")
										input()
								case "3":
									try:
										print("[green][bold]DICA:  1 = Muito Previsivel, 40 = Pouco Previsivel")
										inp5 = Prompt.ask("[yellow][CONFIG][/] [hot_pink][bold]Previsibilidade")
										info.top_k = int(inp5)
									except ValueError:
										print("[red][bold][ERRO]: Apenas use numeros inteiros.")
										input()
								case "4":
									inp5 = Prompt.ask("[yellow][CONFIG][/]: Coloque a linguagem nova")
									info.lang = inp5
								case "5":
									break
					case "4":
						break
		case "3":
			clear()
			exit()
