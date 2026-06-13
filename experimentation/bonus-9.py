feet_inches = input("Enter feet and inches: ")


def convert (user_input):
      try:
          parts = user_input.split(' ')
          feet = float(parts[0])
          inches = float(parts[1])

          meters = feet * 0.3048 + inches * 0.0254
          return meters
      except  Exception as e:
          print(e)


print(convert(feet_inches))
