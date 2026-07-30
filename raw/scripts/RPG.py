# Usa esse comando antes de rodar: "pip install rich, pyfiglet" no seu terminal :D

import random, os, threading, pyfiglet, time
from rich import print
from rich.prompt import Prompt

items = ["cure", "poison", "food", "bomb"]

class plrinfo:
	stamina = 5
	attack = 1
	defense = 0
	base_hp = 3
	coins = 5
	backpack = []

	@staticmethod
	def hp():
		return plrinfo.base_hp + plrinfo.defense

class bossinfo:
	hp = 3 * plrinfo.attack
	ohp = 3 * plrinfo.attack
	stamina = 5
	attack = 1
	defensa = 0.2

class action:
	@staticmethod
	def attack(sucess):
		if sucess == True:
			bossinfo.hp -= plrinfo.attack
		else:
			return "Falhou para atacar!"

	@staticmethod
	def bossattack(sucess, dmg):
		if sucess == True:
			plrinfo.base_hp -= bossinfo.attack
		else:
			return "Boss tentou te atacar majs nao sucedeu!"
	
	@staticmethod
	def getst():
		while True:
			plrinfo.stamina += 1
			print(f"[green][bold]Voce ganhou +1 Stamina! | Stamina: {plrinfo.stamina}")
			time.sleep(60)

def cls():
	if os.name == "nt":
		os.system("cls")
	else:
		os.system("clear")

t = threading.Thread(target=action.getst)
t.start()

while True:
	bossinfo.hp = bossinfo.ohp
	cls()
	
	r = pyfiglet.figlet_format("R", font="slant").split("\n")
	p = pyfiglet.figlet_format("P", font="slant").split("\n")
	g = pyfiglet.figlet_format("G", font="slant").split("\n")

	for rl, pl, gl in zip(r, p, g):
 	   print(f"[blue]{rl} [yellow] {pl} [red] {gl}")
	print("[blue][bold]R[/bold]ole     [yellow][bold]P[/bold]laying      [red][bold]G[/bold]ame")
	print()
	print(f"Inventario: {plrinfo.backpack} | [yellow]Moedas: {plrinfo.coins}")
	print()
	print("1. [bold]Explorar")
	print("2. [bold]Ferreiro")
	print("3. [bold]Sair")
	if plrinfo.backpack == []:
		pass
	else:
		print("4. [bold]Usar Item")
	print()
	inp = Prompt.ask("[green]Oque voce dejesa fazer? [1/2/3]")

	match inp:
		case "1":
			rc1 = random.randint(0, 4)

			if rc1 == 0:
				print("[red]Voce encontrou um [bold]BOSS[/]...\n")
				while True:
					if plrinfo.base_hp <= 0:
						cls()
						print("[bold][red]Voce perdeu...")
						input()
						break
					elif bossinfo.hp <= 0:
						print("[green][bold]Voce Ganhou!! & Ganhou Moedas!")
						plrinfo.coins += random.randint(5, 15)
						input()
						break

					cls()
					print(f"[red]INFORMAÇOES[/]\n\n[green]Sua Vida: {plrinfo.hp()}\nSua Stamina: {plrinfo.stamina}\n[/][red]Vida do Boss: {bossinfo.hp}\nStamina do boss: {bossinfo.stamina}[/]\n\n1. [bold]Atacar Boss[/]\n2. [bold]Correr[/]\n3. [bold]Usar Item[/]\n")
					pinp = Prompt.ask("[cyan][JOGO][/]: [green]Oque voce dejesa fazer?")

					match pinp:
						case "1":
							rc3 = random.randint(0, 2)

							if rc3 == 0:
								if plrinfo.stamina > 0:
									action.attack(True)
									print("[bold][green]Voce ataca o boss!")
									plrinfo.stamina -= 1
									input()
								else:
									print("[red][bold]Voce nao tem stamina para atacar!")
									input()
							else:
								action.bossattack(True, 1)
								print("[bold][red]Voce nao consegue atacar o boss e ele te ataca...")
								input()

						case "2":
							rc3 = random.randint(0, 3)

							if rc3 == 3:
								print("[bold][red]Voce nao correu a tempo..., o Boss te pegou.")
								action.bossattack(True, 1)
								input()
							else:
								if plrinfo.stamina > 0:
									print("[green][bold]Voce corre da batalha, [red]COVARDE!")
									plrinfo.stamina -= 1
									input()
									break
								else:
									cls()
									print("[red][bold]Voce nao consegue correr!")
									input()

						case "3":
							if len(plrinfo.backpack) < 1:
								print("[red][bold]Voce nao tem items para usar!")
								input("")
							else:
								print(f"Seus Items: {plrinfo.backpack}\n")
								for i, item in enumerate(plrinfo.backpack, start=1):
									print(f"{i}. {item}")

								try:
									inp2 = int(Prompt.ask("[green][bold]Item para usar"))
								except ValueError:
									print("Coloque um numero!")
									continue

								try:
									itemname = plrinfo.backpack.pop(inp2 - 1)
								except:
									print("Item Nao Existe!")
									input()
									continue

								if itemname == "cure":
									print("[green][bold]Voce usou uma cura e ganhou +1 de vida :D")
									plrinfo.base_hp += 1
									input()
								elif itemname == "poison":
									print("[green][bold]Voce usou a poison no boss e ele perdeu 1 de vida!")
									bossinfo.hp -= 1
									input()
								elif itemname == "food":
									print("[green][bold]Voce usou a comida e ganhou stamima!")
									plrinfo.stamina += random.randint(1, 3)
									input()
								elif itemname == "bomb":
									print("[green][bold]Voce jogou uma bomba no boss e ele perdeu -2 de vida! :D")
									bossinfo.hp -= 2
									input()
								else:
									print("[red][bold]Item nao existente!")
									input()

			elif rc1 == 4:
				r = random.choice(items)

				if r in plrinfo.backpack:
					print(f"[yellow][bold]Voce achou um item que voce ja tinha! {r}")
				else:
					plrinfo.backpack.append(r)
					print(f"[yellow][bold]Voce Achou Um Item... Aleatorio! {r}")

				input()

			else:
				rc2 = random.randint(0, 2)

				if rc2 == 0:
					ran = random.randint(1, 5)
					plrinfo.coins += ran
					print(f"[green][bold]Voce explorou e encontrou {ran} moedas no chao!")
					input()
				else:
					print("[green]Voce explorou, mais nao encontrou nada :(")
					input()

		case "2":
			cls()
			while True:
				cls()
				msg = pyfiglet.figlet_format("Ferreiro", font="slant")
				print(f"[yellow]{msg}")
				print()
				print(f"[green][bold]Vida: {plrinfo.hp()}, Ataque: {plrinfo.attack}")
				print("1. [bold]Aumentar Vida (1 Vez (5 Coins/hp))")
				print("2. [bold]Aumentar Dano (Sempre, (15 Coins/attack))")
				print("3. [bold]Aumentar Vida (Para Sempre (15 Coins/hp))")
				print("4. [bold]Sair Do Ferreiro")
				print()
				inp3 = Prompt.ask("[cyan][JOGO][/]: [green]Oque voce dejesa fazer?:")

				match inp3:
					case "1":
						if plrinfo.coins >= 5:
							plrinfo.base_hp += 1
							plrinfo.coins -= 5
							print(f"[bold][green]Voce agora tem {plrinfo.hp()} de vida temporaria!")
							input()
						else:
							print("[orange][bold]Voce nao tem dinheiro para comprar isso!")
							input()

					case "2":
						if plrinfo.coins >= 15:
							plrinfo.attack += 1
							plrinfo.coins -= 15
							print(f"[bold][green]Voce agora tem {plrinfo.attack} de dano!")
							input()
						else:
							print("[red][bold]Voce nao tem dinheiro para comprar isso!")
							input()

					case "3":
						if plrinfo.coins >= 15:
							plrinfo.defense += 1
							plrinfo.coins -= 15
							print(f"[bold][green]Voce agora tem {plrinfo.hp()} de vida!")
							input()
						else:
							print("[red][bold]Voce nao tem dinheiro para comprar isso!")
							input()

					case "4":
						break

		case "3":
			cls()
			exit()

		case "4":
			if len(plrinfo.backpack) < 1:
				print("[red][bold]Voce nao tem items para usar!")
				input("")
			else:
				print(f"Seus Items: {plrinfo.backpack}\n")
				for i, item in enumerate(plrinfo.backpack, start=1):
					print(f"{i}. {item}")
				
				try:
					inp2 = int(Prompt.ask("[green][bold]Item para usar"))
				except ValueError:
					print("Coloque um numero!")
					input()
					continue

				if inp2 < 1 or inp2 > len(plrinfo.backpack):
					print("Item nao existe!")
					input()
					continue

				itemname = plrinfo.backpack.pop(inp2 - 1)

				if itemname == "cure":
					print("[green][bold]Voce usou uma cura e ganhou +1 de vida temporaria :D")
					plrinfo.base_hp += 1
					input()

				elif itemname == "poison":
					print("[red][bold]Voce nao tem um uso para isso...")
					input()

				elif itemname == "food":
					print("[green][bold]Voce usou a comida e ganhou stamina!")
					plrinfo.stamina += random.randint(1, 3)
					input()

				elif itemname == "bomb":
					print("[red][bold]Voce nao tem um uso para isso...")
					input()

				else:
					print("[red][bold]Item nao existente!")
					input()				
