
WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

def insert():
  file = input("Insert filename: ")
  print(f'Reading file "{file}".')
  filehandler = open(file, "r")
  filehandler.readline()

  listtimestamp = []

  for line in filehandler:
    line = line.rstrip("\n")

    if line != "":
      index = line.split(";")

      timestamp = {}
      timestamp["weekday"] = index[0]
      timestamp["hour"] = float(index[1])
      timestamp["consumption"] = float(index[2])
      timestamp["price"] = float(index[3])

      listtimestamp.append(timestamp)

  filehandler.close()
  return listtimestamp


def analyse(listt):
  usage = [0, 0, 0, 0, 0, 0, 0]
  cost = [0, 0, 0, 0, 0, 0, 0]
  gatherer = []

  print("Analysing timestamps.")

  for line in listt:
    for i in range(len(WEEKDAYS)):
      if line["weekday"] == WEEKDAYS[i]:
        usage[i] += line["consumption"]
        cost[i] += line["consumption"] * line["price"]

  for i in range(7):
    gatherer.append(
      f" - {WEEKDAYS[i]} usage {usage[i]:.2f} kWh, cost {cost[i]:.2f} €"
    )

  return gatherer


def display(result):
  print("Displaying results.")
  print("### Electricity consumption summary ###")

  for i in range(7):
    print(result[i])

  print("### Electricity consumption summary ###")


def main():
  print("Program starting.")

  file = insert()
  analysed = analyse(file)
  display(analysed)

  print("Program ending.")


if __name__ == "__main__":
  main()
