# this is only a test for python lol

from rich import print as p
from time import sleep as w
from rich.prompt import Prompt
from rich.progress import Progress
from random import randint as rand

a = rand(1, 5)
b = rand(1, 10)

print(f"[green]lol[/]: {a}, {b}")

with Progress() as progress:
  t = progress.add_task("[green]green test lmao[/]",total=100)

  while not progress.finished:
    progress.update(t,advance=5)
    w(1)

# gosh fuck i hate browser >:(

gah = Prompt.ask("are you [green]gay?[/]")

if gah.lower() == "y":
  print("lol gayass")
elif gah.lower() == "n":
  print("lie = [green]True[/]")
else:
  print(f"i will take {gah} as a yes.")

# thats all idk man
