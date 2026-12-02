# I'm British btw so I use colour instead of color.

# We'll convert all formats to RGB first, then convert from RGB to the desired format. This is because RGB is the typical colour format for computers.

# Potential supported colour formats:

# RGB: R, G, B - The main format, all other formats will be converted to this first. - Implemented and tested.
# HEX: #RRGGBB or #RGB - To rgb and from rgb implemented - Needs testing.
# HSL: H, S%, L% - To rgb and from rgb implemented - Needs testing.
# CMYK: C, M, Y, K - Not implemented yet.

# X to RGB conversions:


def HEX2RGB(Hex: str):
  if not Hex.startswith('#'):
    raise ValueError("HEX code must start with '#'")
  Hex = Hex.lstrip('#')
  if len(Hex) not in (6, 3) or not all(c in '0123456789ABCDEFabcdef' for c in Hex):
      raise ValueError("HEX code must be in the format #RRGGBB or #RGB and contain valid hexadecimal characters.")
  if len(Hex) == 3:
    Hex = ''.join([c*2 for c in Hex])
  
  r = int(Hex[0:2], 16)
  g = int(Hex[2:4], 16)
  b = int(Hex[4:6], 16)
  return f"{r}, {g}, {b}"

def HSL2RGB(h: float, s: float, l: float):
  s = s / 100
  l = l / 100

  C = (1 - abs(2 * l - 1)) * s
  X = C * (1 - abs((h / 60) % 2 - 1))
  m = l - C / 2

  if h < 60:
    r, g, b = C, X, 0
  elif h < 120:
    r, g, b = X, C, 0
  elif h < 180:
    r, g, b = 0, C, X
  elif h < 240:
    r, g, b = 0, X, C
  elif h < 300:
    r, g, b = X, 0, C
  else:
    r, g, b = C, 0, X

  r = round((r + m) * 255)
  g = round((g + m) * 255)
  b = round((b + m) * 255)

  return f"{r}, {g}, {b}"

# RGB to x conversions:

def RGB2HSL(r: float, g: float, b: float):

  if not (0 <= r <= 255 and 0 <= g <= 255 and 0 <= b <= 255):
    raise ValueError("RGB values must be in the range [0, 255]")
  r, g, b = r / 255.0, g / 255.0, b / 255.0

  Max = max(r, g, b)
  Min = min(r, g, b)
  Delta = Max - Min

  # Calculate Lightness
  Lightness = (Max + Min) / 2

  if Delta == 0:
    Hue = 0
    Saturation = 0
  else:
    # Calculate Saturation
    Saturation = Delta / (1 - abs(2 * Lightness - 1))

    # Calculate Hue
    if Max == r:
      Hue = 60 * (((g - b) / Delta) % 6)
    elif Max == g:
      Hue = 60 * (((b - r) / Delta) + 2)
    else:
      Hue = 60 * (((r - g) / Delta) + 4)

  # Format the output values
  Hue = round(Hue, 1)
  Saturation = round(Saturation * 100, 1)
  Lightness = round(Lightness * 100, 1)

  return f"{Hue}, {Saturation}%, {Lightness}%"

def RGB2HEX(r: float, g: float, b: float):
  if not (0 <= r <= 255 and 0 <= g <= 255 and 0 <= b <= 255):
    raise ValueError("RGB values must be in the range [0, 255]")
  RHex = f"{r:02X}"
  GHex = f"{g:02X}"
  BHex = f"{b:02X}"
  if RHex[0] == RHex[1] and GHex[0] == GHex[1] and BHex[0] == BHex[1]:
    return f"Shorthand Form: #{RHex[0]}{GHex[0]}{BHex[0]} Longhand Form: #{RHex}{GHex}{BHex}"
  else:
    return f"#{RHex}{GHex}{BHex}"

# Well this is the part where I create all the testing stuff...

# I'll generate a random colour in RGB format, then convert it to the other formats and back to RGB, and check if the final RGB matches the original RGB. If it does, then the conversion is correct.


def TestConversions():
  HexSuccesses = 0
  HSLSuccesses = 0
  HexFailures = 0
  HSLFailures = 0
  for i in range(10000):  # Run the tests just a million times to be sure.
    import random
    R = random.randint(0, 255)
    G = random.randint(0, 255)
    B = random.randint(0, 255)

    RGB = f"{R}, {G}, {B}"

    # Convert RGB to HEX and back
    Hex = RGB2HEX(R, G, B)
    if "Shorthand Form" in Hex:
      Hex = Hex.split()[2]  # Get the shorthand form
    else:
      Hex = Hex.split()[-1]  # Get the longhand form
    HexResult = HEX2RGB(Hex.split()[-1])

    # Convert RGB to HSL and back
    HSL = RGB2HSL(R, G, B)
    h, s, l = [float(part.strip('%')) for part in HSL.split(',')]
    HSLResult = HSL2RGB(h, s, l)

    if RGB != HexResult:
      print(f"HEX conversion #{i} failed for RGB: {RGB}. Hex was {Hex}. Got: {HexResult}")
      HexFailures += 1
    else:
      print(f"HEX conversion #{i} succeeded for RGB: {RGB}. Hex was {Hex}. Got: {HexResult}")
      HexSuccesses += 1
      
    if RGB != HSLResult:
      print(f"HSL conversion #{i} failed for RGB: {RGB}. HSL was {HSL}. Got: {HSLResult}")
      HSLFailures += 1
    else:
      print(f"HSL conversion #{i} succeeded for RGB: {RGB}. HSL was {HSL}. Got: {HSLResult}")
      HSLSuccesses += 1

  print(f"\nHEX Conversion Successes: {HexSuccesses}, Failures: {HexFailures}")
  print(f"HSL Conversion Successes: {HSLSuccesses}, Failures: {HSLFailures}")

def StartColourConverter():
  ColourConverterRunning = True
  while ColourConverterRunning:
    print('''
    Please select the colour format you would like to convert from:

    1. RGB
    2. HEX
    3. HSL

    4. Exit
    ''')
    Choice = input("Please enter the number of your choice: ")
    try:
      Choice = int(Choice)
    except ValueError:
      print("Invalid input. Please enter a valid number.")
      input("Press Enter to continue...")
      continue

    match Choice:
      case 1:
        R = input("Please enter the Red value (0-255): ")
        G = input("Please enter the Green value (0-255): ")
        B = input("Please enter the Blue value (0-255): ")
        try:
          r = int(R)
          g = int(G)
          b = int(B)
        except ValueError:
          print("Invalid input. Please enter valid numbers.")
          input("Press Enter to continue...")
          continue
        try:
          hex = RGB2HEX(r, g, b)
          hsl = RGB2HSL(r, g, b)
          print(f"HEX: {hex}")
          print(f"HSL: {hsl}")
        except ValueError as e:
          print(e)
          input("Press Enter to continue...")
      case 2:
        Hex = input("Please enter the HEX value (e.g., #RRGGBB or #RGB): ")
        try:
          RGB = HEX2RGB(Hex)
          r, g, b = [int(x) for x in RGB.split(', ')]
          hsl = RGB2HSL(r, g, b)
          print(f"RGB: {RGB}")
          print(f"HSL: {hsl}")
        except ValueError as e:
          print(e)
          input("Press Enter to continue...")
      case 3:
        H = input("Please enter the Hue value (0-360): ")
        S = input("Please enter the Saturation value (0-100%): ")
        L = input("Please enter the Lightness value (0-100%): ")
        try:
          h = float(H)
          s = float(S.strip('%'))
          l = float(L.strip('%'))
        except ValueError:
          print("Invalid input. Please enter valid numbers.")
          input("Press Enter to continue...")
          continue
        try:
          rgb = HSL2RGB(h, s, l)
          r, g, b = [int(x) for x in rgb.split(', ')]
          hex = RGB2HEX(r, g, b)
          print(f"RGB: {rgb}")
          print(f"HEX: {hex}")
        except ValueError as e:
          print(e)
          input("Press Enter to continue...")
      case 4:
        ColourConverterRunning = False
        break
      case _:
        print("Invalid choice. Please select a valid option.")
        input("Press Enter to continue...")

if __name__ == "__main__":
  StartColourConverter()