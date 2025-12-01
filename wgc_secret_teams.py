import random

class Team:
	def __init__(self, name, captain, vice, members):
		self.name = name
		self.captain = captain
		self.vice = vice
		self.members = members
		self.captain_number = 0
		self.vice_captain_number = 0
		self.real_number = 0

	def set_captain_number(self, number):
		self.captain_number = number

	def set_real_number(self, number):
		self.real_number = number
	
	def set_vice_captain_number(self, number):
		self.vice_captain_number = number
	
	def __str__(self):
		return f"Team {self.name}:\n {self.captain}: {self.captain_number}\n {self.vice}: {self.vice_captain_number}\n Real (do not send yet): {self.real_number}"

class Main:
	def __init__(self):
		self.teams = []
		self.allow_duplicate_fakes = random.randint(0, 1)
		# print(f"self.allow_duplicate_fakes: {self.allow_duplicate_fakes}")
		if(self.allow_duplicate_fakes):
			print("Duplicate fakes allowed")
		else:
			print("Duplicate fakes NOT allowed")
	
	def add_team(self, team):
		self.teams.append(team)

	def verify_numbers(self):
		for team in self.teams:
			if(team.captain_number not in range(0 + 1, len(self.teams) + 1)):
				print(f"invalid captain number: {team.captain_number}")
				return False
			if(team.vice_captain_number not in range(0 + 1, len(self.teams) + 1)):
				print(f"invalid vice captain number: {team.vice_captain_number}")
				return False
			if(team.real_number not in range(0 + 1, len(self.teams) + 1)):
				print(f"invalid real captain number: {team.real_number}")
				return False
			if(team.captain_number == team.vice_captain_number):
				print("same number for captain and vice captain")
				return False
			if(team.captain_number != team.real_number and team.vice_captain_number != team.real_number):
				print("neither captain or vice captain got real number")
				return False
		return True
	
	def randomize_numbers(self):
		failsafe = 0
		while(not self.verify_numbers()):
			failsafe += 1
			if failsafe >= 100:
				print("Loop 100, terminating")
				break
			print("randomizing team numbers")
			pool = list(range(0 + 1, len(self.teams) + 1))
			pool_vice = list(range(0 + 1, len(self.teams) + 1))
			random.shuffle(pool), random.shuffle(pool_vice) 
			if self.allow_duplicate_fakes:
				for team in self.teams:
					self.with_duplicate_fakes(team, pool)
			else:
				for team in self.teams:
					self.no_duplicate_fakes(team, pool, pool_vice)
	
	def with_duplicate_fakes(self, team, pool):
		cap_number = pool.pop()
		team.set_captain_number(cap_number)
		vice_pool = list(range(0 + 1, len(self.teams) + 1))
		vice_pool.remove(cap_number)
		random.shuffle(vice_pool)
		team.set_vice_captain_number(vice_pool[0])
		team.set_real_number(team.captain_number)
		flip = random.randint(0, 1)
		# print(flip)
		if(flip == 1):
			# print(f"Flipping captain and vice numbers for {team.name}")
			temp = team.vice_captain_number
			team.set_vice_captain_number(team.captain_number)
			team.set_captain_number(temp)
		# print(team)
	
	def no_duplicate_fakes(self, team, pool, pool_vice):
		cap_number = pool.pop()
		team.set_captain_number(cap_number)
		if pool_vice[len(pool_vice) - 1] == cap_number:
			# print("same number for both last in list")
			if(len(pool_vice) == 1):
				print("can't assign different numbers for last team")
				team.set_vice_captain_number(pool_vice.pop())
			else:
				# print("Not last team")
				temp = pool_vice.pop()
				# print("setting vice number")
				team.set_vice_captain_number(pool_vice.pop())
				pool_vice.append(temp)
		else:
			# print("setting vice number")
			# print(pool_vice)
			team.set_vice_captain_number(pool_vice.pop())
		team.set_real_number(team.captain_number)
		flip = random.randint(0, 1)
		# print(flip)
		if(flip == 1):
			# print(f"Flipping captain and vice numbers for {team.name}")
			temp = team.vice_captain_number
			team.set_vice_captain_number(team.captain_number)
			team.set_captain_number(temp)
		# print(team)

	def print_teams(self):
		for team in self.teams:
			print(team)
	
	def print_instructions(self):
		print("(N.B. don't start DMing people yet!)")
		print("Save the real numbers for each team for later, but keep them secret until later (likely Friday after reset)")
		print("(also save whether duplicate false numbers were allowed, though less important)")
		print("Then, DM each of the people listed the team number next to their name.")
		print("After voting is done, reveal the real team numbers. (TBD details, e.g. add to the chat temporarily, have an alt join OvO and post in alliance chat, etc)")
		print("(Also reveal if duplicate false numbers were allowed then)")
	
m = Main()
m.print_instructions()
m.add_team(Team("Green", "Timber", "Mama Jane", []))
m.add_team(Team("Red", "Falcrest", "Sarcaztiq", []))
m.add_team(Team("Gold", "SHAH", "Chris1069", []))
m.add_team(Team("Celeste", "Lance", "LVR", []))
m.add_team(Team("Pink", "Gelina", "Dupre", []))
m.add_team(Team("Orange", "MacLethal", "Lord Tyson", []))

m.randomize_numbers()
if m.verify_numbers():
	m.print_teams()
else:
	print("Failed to generate valid numbers")
if(m.allow_duplicate_fakes):
	print("Duplicate fakes allowed")
else:
	print("Duplicate fakes NOT allowed")