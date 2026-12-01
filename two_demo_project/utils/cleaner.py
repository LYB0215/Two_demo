import re
def clean_text(t):
  if not isinstance(t,str):
        return ""
  result = re.sub(r"\s+","",t)
  return result