import os

variables = os.environ

for idx, variable in enumerate(variables):
	print(f"{idx}. {variable}")
	
print("\n\n")
print('API_TOKEN' in variables)
