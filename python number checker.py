while True:
  value = input("Enter a number or Quit: ")

  if value.lower() == "quit":
    break
  
  number = int(value)

  if number > 0:
   print("Positive")
  elif number < 0:
      print("Negative")
  else:
   print("Zero")
