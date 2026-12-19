import re

txt = "The rain in Surat city"

# Case-insensitive search for "surat" in the text:
print(re.findall("surat", txt, re.IGNORECASE))

# Same result using the shorthand re.I flag:
print(re.findall("surat", txt, re.I))
