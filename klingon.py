import sys

canon = set()

with open("canon.kli") as f:
    for line in f:
        canon.add(line.strip())

variables = {}

oath = input("Enter Klingon Honor Oath: ")

if oath != "batlh potlh law' yIn potlh puS":
    print("ACCESS DENIED")
    print("Honor oath incorrect.")
    quit()

print("Qapla'!")
with open(sys.argv[1]) as f:
    lines = f.readlines()

for line in lines:
    line = line.strip()

    if not line:
        continue

    if line.startswith("tlhap"):
        _, name, _, value = line.split(maxsplit=3)

        try:
            variables[name] = int(value)
        except:
            variables[name] = value.strip('"')

    elif line.startswith("chel"):
        _, result, a, b = line.split()
        variables[result] = int(variables[a]) + int(variables[b])

    elif line.startswith("Qoch"):
        _, result, a, b = line.split()
        variables[result] = int(variables[a]) - int(variables[b])

    elif line.startswith("boq"):
        _, result, a, b = line.split()
        variables[result] = int(variables[a]) * int(variables[b])

    elif line.startswith("pak"):
        _, varname = line.split()
        variables[varname] = input(">> ")

    elif line.startswith("jatlh"):
        arg = line[5:].strip()

        if arg in variables:
            print(variables[arg])
        else:
            print(arg.strip('"'))